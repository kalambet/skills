#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["PyYAML==6.0.3"]
# ///

from __future__ import annotations

import argparse
import hashlib
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

from generate_adapters import (
    ConfigError,
    load_markdown,
    load_yaml_mapping,
    require_mapping,
    require_string,
    require_strings,
)

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
VERSION = re.compile(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\Z")
OWNER = "agent-skills-package-v1"
BLOCKED = {".git", "synced", "__pycache__", ".venv", "node_modules"}
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")
RESOURCE = re.compile(r"`((?:\./)?references/[^`\s]+)`")


@dataclass(frozen=True, slots=True)
class Package:
    name: str
    version: str
    display_name: str
    description: str
    short_description: str
    skills: tuple[str, ...]


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode()


def name_list(value: object, context: str) -> tuple[str, ...]:
    names = tuple(require_strings(value, context))
    if len(set(names)) != len(names) or any(NAME.fullmatch(name) is None for name in names):
        raise ConfigError(f"invalid or duplicate names: {context}")
    return names


def packages_from_config(config: dict[str, object]) -> list[Package]:
    if type(config.get("version")) is not int or config["version"] != 1:
        raise ConfigError("unsupported package configuration version")
    result: list[Package] = []
    seen: set[str] = set()
    for name, value in require_mapping(config.get("packages"), "packages").items():
        if NAME.fullmatch(name) is None or len(name) > 64:
            raise ConfigError(f"invalid package name: {name}")
        entry = require_mapping(value, name)
        version = require_string(entry.get("version"), f"{name}.version")
        if VERSION.fullmatch(version) is None:
            raise ConfigError(f"invalid package version: {name}")
        short = require_string(entry.get("short_description"), f"{name}.short_description")
        if len(short) > 30:
            raise ConfigError(f"short description exceeds 30 characters: {name}")
        skills = name_list(entry.get("skills"), f"{name}.skills")
        if not skills or seen.intersection(skills):
            raise ConfigError(f"empty or overlapping skill membership: {name}")
        seen.update(skills)
        result.append(
            Package(
                name,
                version,
                require_string(entry.get("display_name"), f"{name}.display_name"),
                require_string(entry.get("description"), f"{name}.description"),
                short,
                skills,
            )
        )
    if not result:
        raise ConfigError("no packages configured")
    return result


def dependency_map(
    config: dict[str, object], key: str, skills: set[str]
) -> dict[str, tuple[str, ...]]:
    result: dict[str, tuple[str, ...]] = {}
    for name, value in require_mapping(config.get(key, {}), key).items():
        if name not in skills:
            raise ConfigError(f"unknown skill in {key}: {name}")
        result[name] = name_list(value, f"{key}.{name}")
    return result


def read_regular(path: Path) -> bytes:
    if path.is_symlink():
        raise ConfigError(f"symlink input is not supported: {path}")
    if not path.is_file():
        raise ConfigError(f"missing regular input file: {path}")
    return path.read_bytes()


def tree_files(root: Path) -> dict[str, bytes]:
    if root.is_symlink() or not root.is_dir():
        raise ConfigError(f"missing or symlinked directory: {root}")
    result: dict[str, bytes] = {}
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if path.name == ".DS_Store":
            continue
        if path.is_symlink():
            raise ConfigError(f"symlink input is not supported: {path}")
        if any(part in BLOCKED or part.startswith(".") for part in relative.parts):
            raise ConfigError(f"unexpected hidden/cache content: {path}")
        if path.is_file():
            result[relative.as_posix()] = read_regular(path)
    return result


def add_file(files: dict[str, bytes], path: str, data: bytes) -> None:
    if path in files:
        raise ConfigError(f"generated resource collides with source: {path}")
    files[path] = data


def prose(text: str) -> str:
    lines: list[str] = []
    fence: str | None = None
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            marker = stripped[:3]
            fence = None if fence == marker else marker if fence is None else fence
        elif fence is None:
            lines.append(line)
    return "\n".join(lines)


def validate_references(files: dict[str, bytes]) -> None:
    for path, data in files.items():
        if not path.endswith(".md"):
            continue
        try:
            text = prose(data.decode("utf-8"))
        except UnicodeDecodeError as error:
            raise ConfigError(f"Markdown is not UTF-8: {path}") from error
        targets = [(target, False) for target in LINK.findall(text)] + [
            (target, True) for target in RESOURCE.findall(text)
        ]
        for raw, skill_relative in targets:
            # Optional Markdown titles are not part of a URL.
            target = raw.strip().removeprefix("<").split('"', 1)[0].strip().removesuffix(">")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            decoded = unquote(parsed.path)
            if decoded.startswith(("/", "~")) or "\\" in decoded:
                raise ConfigError(f"nonportable resource link in {path}: {raw}")
            parts: list[str] = list(PurePosixPath(path).parent.parts)
            for part in PurePosixPath(decoded).parts:
                if part == "..":
                    if not parts:
                        raise ConfigError(f"resource escapes package in {path}: {raw}")
                    parts.pop()
                elif part != ".":
                    parts.append(part)
            resolved = "/".join(parts)
            if resolved not in files:
                # Inline references/... is a skill-root resource convention;
                # actual Markdown links remain relative to their containing file.
                skill_parts = PurePosixPath(path).parts
                if skill_relative and skill_parts[0] == "skills" and len(skill_parts) > 2:
                    resource = "/".join((*skill_parts[:2], decoded.removeprefix("./")))
                    if resource in files:
                        continue
                raise ConfigError(f"missing referenced resource in {path}: {raw}")


def relocate_role_references(
    body: str, companions: tuple[str, ...], source: Path, destination: str
) -> str:
    for reference in set(RESOURCE.findall(prose(body))):
        matches = [
            f"skills/{skill}/{reference}"
            for skill in companions
            if (source / "skills" / skill / reference).is_file()
        ]
        if len(matches) != 1:
            raise ConfigError(f"role resource must resolve to one companion skill: {reference}")
        relative = posixpath.relpath(matches[0], posixpath.dirname(destination))
        body = body.replace(f"`{reference}`", f"`{relative}`")
        # Also link inline resource mentions so runtime loaders have an explicit path.
        body = body.replace(f"`{relative}`", f"[{reference}]({relative})")
    return body


def role_guidance(
    metadata: dict[str, object], companions: tuple[str, ...], destination: str
) -> str:
    lines = [
        "## Exported role constraints",
        "",
        "These are behavioral instructions; they do not establish sandbox permissions.",
    ]
    for key in ("read_only", "shell"):
        value = metadata.get(key)
        if value is not None and type(value) is not bool:
            raise ConfigError(f"role {key} must be a boolean")
    if metadata.get("read_only") is True:
        lines.append("Work read-only: do not edit files or mutate external state.")
    if metadata.get("shell") is False:
        lines.append("Do not execute shell commands in this role.")
    elif metadata.get("shell") is True:
        lines.append("Use shell tools only when available and authorized for this task.")
    for skill in companions:
        relative = posixpath.relpath(f"skills/{skill}/SKILL.md", posixpath.dirname(destination))
        lines.append(f"Read the [{skill} companion skill]({relative}) before working.")
    return "\n".join(lines) + "\n\n"


def build_files(
    package: Package,
    source: Path,
    execution: bytes,
    roles: dict[str, tuple[str, ...]],
    dependencies: dict[str, tuple[str, ...]],
    private: Path | None,
    input_hashes: dict[str, str],
) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    for skill in package.skills:
        root = source / "skills" / skill
        metadata, _ = load_markdown(root / "SKILL.md")
        if metadata.get("name") != skill:
            raise ConfigError(f"skill name does not match directory: {skill}")
        description = require_string(metadata.get("description"), f"{skill}.description")
        if len(description) > 1024:
            raise ConfigError(f"description exceeds 1024 characters: {skill}")
        for dependency in dependencies.get(skill, ()):
            if dependency not in package.skills:
                raise ConfigError(f"missing companion skill for {skill}: {dependency}")
        prefix = f"skills/{skill}/"
        for relative, content in tree_files(root).items():
            if relative.endswith("SKILL.md") and relative != "SKILL.md":
                raise ConfigError(f"nested skill entry point: {skill}/{relative}")
            add_file(files, prefix + relative, content)
            input_hashes[prefix + relative] = digest(content)
        entrypoint = prefix + "SKILL.md"
        if len(files[entrypoint]) > 1024 * 1024:
            raise ConfigError(f"skill entry point exceeds 1 MiB: {skill}")
        add_file(files, prefix + "references/openai-execution.md", execution)
        extra = "\n\n## Target execution resources\n\nBefore executing this workflow, read [execution guidance](references/openai-execution.md).\n"
        for role in roles.get(skill, ()):
            role_path = source / "prompts" / f"{role}.md"
            input_hashes[f"prompts/{role}.md"] = digest(read_regular(role_path))
            role_meta, role_body = load_markdown(role_path)
            if role_meta.get("name") != role:
                raise ConfigError(f"role name mismatch: {role}")
            companions = name_list(role_meta.get("skills", []), f"{role}.skills")
            for dependency in companions:
                if dependency not in package.skills:
                    raise ConfigError(f"missing companion skill for role {role}: {dependency}")
            destination = prefix + f"references/roles/{role}.md"
            resource_skills = tuple(
                dict.fromkeys((skill, *companions, *dependencies.get(skill, ())))
            )
            role_body = relocate_role_references(role_body, resource_skills, source, destination)
            add_file(
                files,
                destination,
                (role_guidance(role_meta, companions, destination) + role_body + "\n").encode(),
            )
            extra += f"- [{role} role](references/roles/{role}.md)\n"
        if skill == "grade-lesson":
            if private is None:
                raise ConfigError(
                    "grade-lesson requires --private-learning with profile.md and settings.yaml"
                )
            overlay = tree_files(private)
            if set(overlay) != {"profile.md", "settings.yaml"}:
                raise ConfigError(
                    "private learning overlay must contain exactly profile.md and settings.yaml"
                )
            load_yaml_mapping(private / "settings.yaml")
            for name, data in overlay.items():
                add_file(files, prefix + "references/private/" + name, data)
                input_hashes["private-learning/" + name] = digest(data)
            extra += "\nRead the [private profile](references/private/profile.md) and [source settings](references/private/settings.yaml). These do not establish file access or migrate a schedule.\n"
        files[entrypoint] += extra.encode()
    manifest: dict[str, object] = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": package.name,
        "version": package.version,
        "description": package.description,
        "extensions": {
            "com.openai": {
                "interface": {
                    "displayName": package.display_name,
                    "shortDescription": package.short_description,
                }
            }
        },
    }
    files["plugin.json"] = json_bytes(manifest)
    validate_references(files)
    return files


def protect_output(output: Path, inputs: list[Path]) -> None:
    for path in inputs:
        resolved = path.resolve()
        if output.is_relative_to(resolved) or resolved.is_relative_to(output):
            raise ConfigError(f"output overlaps an input: {output}")
    if output.is_symlink():
        raise ConfigError(f"symlink output is not supported: {output}")


def verify_owned(output: Path, package: str) -> None:
    directory = output / package
    archive = output / f"{package}.zip"
    record = output / f"{package}.build.json"
    if not any(path.exists() or path.is_symlink() for path in (directory, archive, record)):
        return
    if any(path.is_symlink() for path in (directory, archive, record)):
        raise ConfigError(f"symlink build output: {package}")
    if not record.is_file():
        raise ConfigError(f"refusing to overwrite unmanaged output: {package}")
    value: object = json.loads(record.read_text())
    metadata = require_mapping(value, str(record))
    if metadata.get("owner") != OWNER or metadata.get("package") != package:
        raise ConfigError(f"unrecognized build ownership: {record}")
    expected = require_mapping(metadata.get("files"), "owned files")
    actual = {name: digest(data) for name, data in tree_files(directory).items()}
    if (
        actual != expected
        or not archive.is_file()
        or digest(archive.read_bytes()) != metadata.get("archive_sha256")
    ):
        raise ConfigError(f"refusing to overwrite modified build output: {package}")


def source_revision(source: Path) -> str | None:
    try:
        result = subprocess.run(
            ["git", "-C", str(source), "rev-parse", "HEAD"],
            check=False,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def write_package(
    output: Path,
    package: Package,
    files: dict[str, bytes],
    revision: str | None,
    input_hashes: dict[str, str],
) -> None:
    verify_owned(output, package.name)
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".skill-build-", dir=output) as temporary:
        staging = Path(temporary)
        directory = staging / package.name
        directory.mkdir()
        for name, content in sorted(files.items()):
            path = directory / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        archive = staging / f"{package.name}.zip"
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zipped:
            for name, data in sorted(files.items()):
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                zipped.writestr(info, data)
        with zipfile.ZipFile(archive) as zipped:
            if set(zipped.namelist()) != set(files) or any(
                zipped.read(name) != data for name, data in files.items()
            ):
                raise ConfigError(f"archive verification failed: {package.name}")
        record = staging / f"{package.name}.build.json"
        record.write_bytes(
            json_bytes(
                {
                    "owner": OWNER,
                    "package": package.name,
                    "version": package.version,
                    "source_revision": revision,
                    "source_files": input_hashes,
                    "skills": package.skills,
                    "files": {name: digest(data) for name, data in sorted(files.items())},
                    "archive_sha256": digest(archive.read_bytes()),
                }
            )
        )
        # Recheck ownership after staging, before replacing previously generated files.
        verify_owned(output, package.name)
        existing = output / package.name
        if existing.exists():
            shutil.rmtree(existing)
        directory.replace(existing)
        archive.replace(output / archive.name)
        record.replace(output / record.name)
    print(f"built {package.name}: {len(package.skills)} skills, {len(files)} files")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build self-contained private skill plugins")
    parser.add_argument("config", type=Path)
    parser.add_argument("--source-root", type=Path)
    parser.add_argument("--output", type=Path, default=os.environ.get("SKILLS_PACKAGE_OUTPUT"))
    parser.add_argument(
        "--private-learning", type=Path, default=os.environ.get("SKILLS_PRIVATE_LEARNING")
    )
    parser.add_argument("--package")
    args = parser.parse_args()
    config_path = args.config.expanduser().resolve()
    source = (args.source_root or config_path.parents[2]).expanduser().resolve()
    if args.output is None:
        parser.error("--output or SKILLS_PACKAGE_OUTPUT is required")
    output = args.output.expanduser().absolute()
    if output.is_symlink():
        raise ConfigError(f"symlink output is not supported: {output}")
    output = output.resolve()
    private = args.private_learning.expanduser().absolute() if args.private_learning else None
    inputs = [source, config_path.parent] + ([private] if private else [])
    protect_output(output, inputs)
    config = load_yaml_mapping(config_path)
    packages = packages_from_config(config)
    skills = {name for package in packages for name in package.skills}
    roles = dependency_map(config, "role_resources", skills)
    dependencies = dependency_map(config, "skill_dependencies", skills)
    selected = [
        package for package in packages if args.package is None or package.name == args.package
    ]
    if not selected:
        raise ConfigError(f"unknown package: {args.package}")
    execution = read_regular(config_path.parent / "execution.md")
    failures: list[str] = []
    for package in selected:
        try:
            input_hashes = {
                "adapter/packages.yaml": digest(read_regular(config_path)),
                "adapter/execution.md": digest(execution),
            }
            files = build_files(
                package, source, execution, roles, dependencies, private, input_hashes
            )
            write_package(output, package, files, source_revision(source), input_hashes)
        except (ConfigError, OSError, UnicodeError, json.JSONDecodeError) as error:
            failures.append(f"{package.name}: {error}")
    for failure in failures:
        print(failure, file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ConfigError, OSError, UnicodeError, json.JSONDecodeError) as error:
        raise SystemExit(str(error)) from error
