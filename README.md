# skills

Portable coding-agent configuration: skills, role prompts, workflow commands,
shared instructions, and the generator that adapts them to each harness.
It was split out of [kalambet/dotfiles](https://github.com/kalambet/dotfiles).

## Layout

- `AGENTS.md` — universal instructions
- `skills/` — portable skills (`<name>/SKILL.md`)
- `prompts/` — canonical agent-role prompts
- `commands/` — research, plan, and implement workflows
- `adapters.yaml`, `scripts/` — adapter generation and verification
- `harness-instructions.md` — maintenance guide; read before changing anything
- `records/` — research and plan records

## Install

The harnesses read this repository through `~/.agents`:

```shell
git clone git@github.com:kalambet/skills.git ~/Developer/src/github.com/kalambet/skills
ln -s Developer/src/github.com/kalambet/skills ~/.agents
~/.agents/scripts/sync-adapters.sh --apply
~/.agents/scripts/verify-setup.sh
```

The dotfiles bootstrap does this automatically. The generator needs `uv`.

## Claude Code

Claude Code loads these skills from the claude.ai plugin sync
(`anthropic-skills:*`), not from this checkout, so `~/.claude/skills` must not
link here. After changing a skill, upload it to claude.ai as well. Codex, Amp,
Junie, and OpenCode read `~/.agents/skills` directly.
