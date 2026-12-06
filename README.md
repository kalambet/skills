# skills

Vendor-agnostic personal skills, reusable specialist prompts, workflow commands,
and small adapters for coding-agent harnesses. This repository is the source of
truth; installed plugins and synced directories are distribution outputs.

## Layout

- `skills/<name>/` — 38 portable skills and their supporting resources
- `prompts/` — 23 canonical specialist roles, separate from skill entry points
- `commands/` — portable workflow command sources
- `adapters.yaml` — existing local harness mappings
- `adapters/openai/` — Codex/ChatGPT package membership and execution guidance
- `scripts/` — package building, adapter generation, and isolated verification
- `harness-instructions.md` — maintenance and ownership rules
- `records/` — reviewed research, plans, and validation evidence

Keep imported/synced snapshots, private learner settings, and generated packages
outside `skills/`. A Git ignore rule does not stop runtime skill discovery.

## Shared source installation

```shell
git clone git@github.com:kalambet/skills.git ~/Developer/src/github.com/kalambet/skills
ln -s Developer/src/github.com/kalambet/skills ~/.agents
```

The dotfiles bootstrap can establish this link. Read the maintenance guide before
applying adapters. The generator needs `uv`; validate changes in temporary fixtures
before writing to an installed harness. Existing Junie/OpenCode schema limitations
remain documented in the guide.

## Codex and ChatGPT

Build two self-contained skills-only plugins from the canonical sources:

```shell
uv run --script scripts/build_skill_packages.py adapters/openai/packages.yaml \
  --output ~/.local/share/agent-skills/build/openai \
  --private-learning ~/.config/agent-skills/private/learning
```

`kalambet-engineering` contains 37 skills and reachable role guidance.
`kalambet-learning` contains `grade-lesson` and a private profile/configuration.
The learning overlay directory must contain `profile.md` and `settings.yaml`;
use `adapters/openai/learning.example.yaml` as a settings example. Keep actual
profile values outside Git. To build engineering without private learning data,
select `--package kalambet-engineering`.

Upload each ZIP through Plugin Creator as a private plugin. Save the returned
plugin and release identities locally; update that identity on subsequent
releases, rather than creating duplicate plugins. Read back all authored files,
check component diagnostics, install, and test in a fresh session. Cloud storage
of instructions does not provide repository, vault, tool, or schedule access.

For the plugin-based local installation, disable exact canonical skill paths in
Codex configuration after verifying the replacement. Do not disable by skill
name: that may also hide the plugin. Preserve canonical sources for other clients.
Codex IDE currently needs standalone skills; see the migration record for the
[source-selection procedure](records/codex-chatgpt-skills/operations.md) and its
verified CLI fallback. IDE behavior remains untested.

Disable automatic imports in Codex Settings → Import when adopting these curated
packages, so an import from another harness does not recreate old personal copies.
Existing vendor plugins remain vendor-managed; refresh them selectively. Never
remove an entire vendor marketplace to clean personal imports.

## Other harnesses

Claude currently consumes its own cloud/plugin sync and native agents. Keep its
actual sync directory intact; do not symlink `~/.claude/skills` to the canonical
tree on top of that installation. Publishing new versions to Claude is a separate
target release. Amp, Junie, and OpenCode retain their documented canonical
skill discovery and adapter support levels.

## Verification

```shell
scripts/test-adapters.sh ~/.agents
scripts/test-skill-packages.sh
scripts/sync-adapters.sh --check --target codex
```

A full adapter check can report pre-existing drift in other harnesses. A targeted
Codex check must preserve those files and ownership entries. The old Codex
research/plan/implement prompt wrappers are retired only when the ownership
manifest proves they are unchanged; the skills supply those entry points.

See `records/codex-chatgpt-skills/` for the migration plan, evidence, and cleanup
boundaries. Retain recovery archives outside discovery; never hand-edit caches.
