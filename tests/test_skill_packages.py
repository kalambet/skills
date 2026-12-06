from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml

BUILDER = Path(__file__).resolve().parents[1] / "scripts/build_skill_packages.py"


class PackageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(prefix="skill-packages-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        self.source = self.root / "source"
        self.adapter = self.source / "adapters/openai"
        self.adapter.mkdir(parents=True)
        self.output = self.root / "output"
        self.private = self.root / "private"
        self.private.mkdir()
        (self.private / "profile.md").write_text("Private teaching profile.\n")
        (self.private / "settings.yaml").write_text("lesson_directory: lessons\n")
        self.skill("example", "Read [guide](references/guide.md) and `references/guide.md`.")
        (self.source / "skills/example/references").mkdir()
        (self.source / "skills/example/references/guide.md").write_text(
            "Guide with Arc<Mutex<T>>.\n"
        )
        self.skill("grade-lesson", "Grade a lesson from an available source.")
        (self.source / "prompts").mkdir()
        (self.source / "prompts/expert.md").write_text(
            "---\nname: expert\nskills: [example]\n---\nExpert role.\n"
        )
        self.config = {
            "version": 1,
            "packages": {
                "engineering": self.package("example"),
                "learning": self.package("grade-lesson"),
            },
            "role_resources": {"example": ["expert"]},
            "skill_dependencies": {},
        }
        (self.adapter / "execution.md").write_text("Use available tools.\n")
        self.save_config()

    def package(self, skill: str) -> dict[str, object]:
        return {
            "version": "0.1.0",
            "display_name": "Test skills",
            "description": "Fixture skills",
            "short_description": "Fixture skills",
            "skills": [skill],
        }

    def skill(self, name: str, body: str) -> None:
        directory = self.source / "skills" / name
        directory.mkdir(parents=True)
        (directory / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: Fixture skill\n---\n{body}\n"
        )

    def save_config(self) -> None:
        (self.adapter / "packages.yaml").write_text(yaml.safe_dump(self.config))

    def run_builder(self, *args: str, private: bool = True) -> subprocess.CompletedProcess[str]:
        command = [
            sys.executable,
            str(BUILDER),
            str(self.adapter / "packages.yaml"),
            "--output",
            str(self.output),
        ]
        if private:
            command.extend(["--private-learning", str(self.private)])
        return subprocess.run(
            command + list(args), capture_output=True, text=True, timeout=30, check=False
        )

    def test_self_contained_reproducible_archive(self) -> None:
        first = self.run_builder()
        self.assertEqual(first.returncode, 0, first.stderr)
        archive = self.output / "engineering.zip"
        initial = archive.read_bytes()
        second = self.run_builder()
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(initial, archive.read_bytes())
        with zipfile.ZipFile(archive) as package:
            names = set(package.namelist())
            self.assertIn("skills/example/references/roles/expert.md", names)
            self.assertEqual(
                package.read("skills/example/references/guide.md"), b"Guide with Arc<Mutex<T>>.\n"
            )
            self.assertFalse(any("private" in name or "grade-lesson" in name for name in names))
            manifest = json.loads((self.output / "engineering.build.json").read_text())
            self.assertEqual(set(manifest["files"]), names)
            for name in names:
                self.assertEqual(
                    hashlib.sha256(package.read(name)).hexdigest(), manifest["files"][name]
                )
        with zipfile.ZipFile(self.output / "learning.zip") as package:
            self.assertIn("skills/grade-lesson/references/private/profile.md", package.namelist())
        # Built bytes remain usable with no canonical checkout available.
        self.source.rename(self.root / "source-offline")
        with zipfile.ZipFile(archive) as package:
            self.assertIn(b"Expert role", package.read("skills/example/references/roles/expert.md"))

    def test_missing_private_overlay_does_not_prevent_engineering(self) -> None:
        result = self.run_builder(private=False)
        self.assertEqual(result.returncode, 1)
        self.assertTrue((self.output / "engineering.zip").exists())
        self.assertFalse((self.output / "learning.zip").exists())

    def test_selected_package_does_not_need_private_overlay(self) -> None:
        result = self.run_builder("--package", "engineering", private=False)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_resource_is_rejected(self) -> None:
        (self.source / "skills/example/references/guide.md").unlink()
        result = self.run_builder("--package", "engineering")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing referenced resource", result.stderr)
        self.assertFalse(self.output.exists())

    def test_asset_inline_references_are_relative_to_skill_root(self) -> None:
        asset = self.source / "skills/example/assets/template.md"
        asset.parent.mkdir()
        asset.write_text("Read `references/guide.md`.\n")
        result = self.run_builder("--package", "engineering")
        self.assertEqual(result.returncode, 0, result.stderr)
        asset.write_text("Read [guide](references/guide.md).\n")
        result = self.run_builder("--package", "engineering")
        self.assertIn("missing referenced resource", result.stderr)

    def test_configured_engineering_package_is_self_contained(self) -> None:
        repository = BUILDER.parents[1]
        result = subprocess.run(
            [
                sys.executable,
                str(BUILDER),
                str(repository / "adapters/openai/packages.yaml"),
                "--package",
                "kalambet-engineering",
                "--output",
                str(self.output),
            ],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        config = yaml.safe_load((repository / "adapters/openai/packages.yaml").read_text())
        expected = set(config["packages"]["kalambet-engineering"]["skills"])
        with zipfile.ZipFile(self.output / "kalambet-engineering.zip") as package:
            actual = {
                name.split("/")[1] for name in package.namelist() if name.endswith("/SKILL.md")
            }
            self.assertEqual(actual, expected)
            self.assertFalse(
                any("/private/" in name or "/synced/" in name for name in package.namelist())
            )

    def test_missing_role_dependency_is_rejected(self) -> None:
        (self.source / "prompts/expert.md").write_text(
            "---\nname: expert\nskills: [missing]\n---\nRole\n"
        )
        result = self.run_builder("--package", "engineering")
        self.assertIn("missing companion skill", result.stderr)
        self.assertNotEqual(result.returncode, 0)

    def test_role_constraints_and_relative_resources_survive_export(self) -> None:
        (self.source / "prompts/expert.md").write_text(
            "---\nname: expert\nskills: [example]\nread_only: true\nshell: false\n---\n"
            "Read `references/guide.md`.\n"
        )
        result = self.run_builder("--package", "engineering")
        self.assertEqual(result.returncode, 0, result.stderr)
        role = (self.output / "engineering/skills/example/references/roles/expert.md").read_text()
        self.assertIn("do not edit files", role)
        self.assertIn("Do not execute shell commands", role)
        self.assertIn("(../../SKILL.md)", role)
        self.assertIn("(../guide.md)", role)

    def test_role_resource_can_resolve_via_consuming_skill(self) -> None:
        (self.source / "prompts/expert.md").write_text(
            "---\nname: expert\nskills: []\n---\nRead `references/guide.md`.\n"
        )
        result = self.run_builder("--package", "engineering")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_duplicate_and_traversal_names_rejected(self) -> None:
        for names in (["example", "example"], ["../example"]):
            with self.subTest(names=names):
                self.config["packages"]["engineering"]["skills"] = names
                self.save_config()
                result = self.run_builder()
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(self.output.exists())

    def test_symlink_and_nested_skill_rejected(self) -> None:
        bad = self.source / "skills/example/references/bad"
        bad.symlink_to(self.private / "profile.md")
        result = self.run_builder("--package", "engineering")
        self.assertIn("symlink", result.stderr)
        bad.unlink()
        (bad.parent / "SKILL.md").write_text("nested entrypoint")
        result = self.run_builder("--package", "engineering")
        self.assertIn("nested skill", result.stderr)

    def test_hidden_and_cache_content_rejected(self) -> None:
        for name in (".git", "synced"):
            with self.subTest(name=name):
                bad = self.source / "skills/example" / name
                bad.mkdir()
                result = self.run_builder("--package", "engineering")
                self.assertIn("hidden/cache", result.stderr)
                bad.rmdir()

    def test_resource_escape_rejected(self) -> None:
        (self.source / "skills/example/SKILL.md").write_text(
            "---\nname: example\ndescription: Example\n---\n[secret](../../../private/profile.md)\n"
        )
        result = self.run_builder("--package", "engineering")
        self.assertIn("escapes package", result.stderr)

    def test_unmanaged_and_modified_outputs_preserved(self) -> None:
        self.output.mkdir()
        (self.output / "engineering").mkdir()
        sentinel = self.output / "engineering/user.txt"
        sentinel.write_text("user data")
        result = self.run_builder("--package", "engineering")
        self.assertIn("unmanaged", result.stderr)
        self.assertEqual(sentinel.read_text(), "user data")
        sentinel.unlink()
        sentinel.parent.rmdir()
        self.assertEqual(self.run_builder("--package", "engineering").returncode, 0)
        guide = self.output / "engineering/skills/example/references/guide.md"
        guide.write_text("edited")
        result = self.run_builder("--package", "engineering")
        self.assertIn("modified", result.stderr)
        self.assertEqual(guide.read_text(), "edited")

    def test_output_overlap_and_private_extras_rejected(self) -> None:
        result = self.run_builder("--output", str(self.source / "build"))
        self.assertIn("overlaps", result.stderr)
        (self.private / "unrelated.txt").write_text("not a profile")
        result = self.run_builder("--package", "learning")
        self.assertIn("exactly profile.md and settings.yaml", result.stderr)


if __name__ == "__main__":
    unittest.main()
