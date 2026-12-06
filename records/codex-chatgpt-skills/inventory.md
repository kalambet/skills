# Skill migration inventory

Observed 2026-12-06. Research artifact only; no entries migrated or removed.

## Canonical personal skills

All 34 have body-identical claude-cowork cache copies and matching supporting resources. The repository synced snapshot has body drift only in pickup and warp.

| Skill | Files | Required migration consideration |
| --- | ---: | --- |
| `ai-dev` | 5 | Keep domain guidance; package all resources and verify referenced capabilities |
| `apple-dev` | 6 | Keep domain guidance; package all resources and verify referenced capabilities |
| `apple-reviewer` | 5 | Keep domain guidance; package all resources and verify referenced capabilities |
| `distributed-systems-architecture` | 6 | Keep domain guidance; package all resources and verify referenced capabilities |
| `feature-team` | 1 | Stage specialist work to capacity; bound review loop; include role dependencies |
| `implement` | 1 | Preserve research/plan approval gates and cross-skill dependency |
| `librarian` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `llm-system-architecture` | 8 | Keep domain guidance; package all resources and verify referenced capabilities |
| `ml-reviewer` | 5 | Keep domain guidance; package all resources and verify referenced capabilities |
| `oracle` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `pickup` | 1 | Preserve instruction discovery and repo access; reject faulty synced replacement |
| `plan` | 1 | Preserve research/plan approval gates and cross-skill dependency |
| `pr-review` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `python-architect` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `python-developer` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `python-reviewer` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `python-team` | 1 | Replace harness tool assumptions; preserve persistent agents and isolated reviewer |
| `research` | 1 | Preserve research/plan approval gates and cross-skill dependency |
| `research-plan-implement` | 1 | Preserve research/plan approval gates and cross-skill dependency |
| `rust-architect` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `rust-developer` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `rust-reviewer` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `rust-team` | 1 | Replace harness tool assumptions; preserve persistent agents and isolated reviewer |
| `solidity-architect` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `solidity-developer` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `solidity-reviewer` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `solidity-team` | 1 | Replace harness tool assumptions; preserve persistent agents and isolated reviewer |
| `system-design-team` | 5 | Preserve independent architects, references, debate protocol, and explicit capability check |
| `typescript-architect` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `typescript-developer` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `typescript-reviewer` | 1 | Keep domain guidance; package all resources and verify referenced capabilities |
| `typescript-team` | 1 | Replace harness tool assumptions; preserve persistent agents and isolated reviewer |
| `warp` | 4 | Preserve instruction discovery and repo access; reject faulty synced replacement |
| `web3-architecture` | 5 | Keep domain guidance; package all resources and verify referenced capabilities |

## Additional custom skills

These four are plugin-origin skills absent from canonical skills/. Inspect original Claude copies and cached versions before adoption.

| Skill | Migration consideration |
| --- | --- |
| `ansible-spec` | Portable spec workflow; replace team/model/argument mechanics and resolve specialist roles |
| `ansible-implementation` | Preserve approvals and review; map team lifecycle and missing specialist roles |
| `ansible-review` | Preserve diff scoping; resolve specialist roles and optional explicit GitHub posting |
| `grade-lesson` | Separate reusable grading from private profile, vault location, and schedule dependencies |

## Existing canonical roles and synced skill exports

These are 23 roles, not 23 additional independent domain sources. Derive target role artifacts from prompts/.

| Canonical prompt | Synced skill export |
| --- | --- |
| `prompts/ai-apple-engineer.md` | `ai-apple-engineer` |
| `prompts/ai-architect.md` | `ai-architect` |
| `prompts/apple-engineer.md` | `apple-engineer` |
| `prompts/apple-reviewer.md` | `apple-reviewer-agent` |
| `prompts/distributed-systems-architect.md` | `distributed-systems-architect` |
| `prompts/full-reviewer.md` | `full-reviewer` |
| `prompts/librarian.md` | `librarian-agent` |
| `prompts/llm-system-architect.md` | `llm-system-architect` |
| `prompts/ml-reviewer.md` | `ml-reviewer-agent` |
| `prompts/oracle.md` | `oracle-agent` |
| `prompts/python-architect.md` | `python-architect-agent` |
| `prompts/python-developer.md` | `python-developer-agent` |
| `prompts/python-reviewer.md` | `python-reviewer-agent` |
| `prompts/rust-architect.md` | `rust-architect-agent` |
| `prompts/rust-developer.md` | `rust-developer-agent` |
| `prompts/rust-reviewer.md` | `rust-reviewer-agent` |
| `prompts/solidity-architect.md` | `solidity-architect-agent` |
| `prompts/solidity-developer.md` | `solidity-developer-agent` |
| `prompts/solidity-reviewer.md` | `solidity-reviewer-agent` |
| `prompts/typescript-architect.md` | `typescript-architect-agent` |
| `prompts/typescript-developer.md` | `typescript-developer-agent` |
| `prompts/typescript-reviewer.md` | `typescript-reviewer-agent` |
| `prompts/web3-architect.md` | `web3-architect` |

## Upstream-owned synced skills

Retain these through vendor/plugin distribution. Do not copy their implementation into the personal baseline. The actual Claude sync also contains artifact-emulator.

| Skill | Recorded source |
| --- | --- |
| `built-in-browser` | `anthropic-example` |
| `chrome-browser` | `anthropic-example` |
| `computer-use` | `anthropic-example` |
| `deep-research` | `anthropic-example` |
| `docs` | `anthropic-example` |
| `docx` | `anthropic` |
| `google-workspace` | `anthropic-example` |
| `import-memory` | `anthropic-example` |
| `learn` | `anthropic-example` |
| `mcp-builder` | `anthropic-example` |
| `morning` | `anthropic-example` |
| `pdf` | `anthropic` |
| `pptx` | `anthropic` |
| `skill-creator` | `anthropic-example` |
| `slack-gif-creator` | `anthropic-example` |
| `xlsx` | `anthropic` |

## Cached distribution summary

Counts represent SKILL.md files on disk, including versions; they are not unique active plugin counts.

| Cache provider | Skill files |
| --- | ---: |
| `claude-cowork` | 238 |
| `claude-plugins-official` | 0 |
| `openai-bundled` | 1 |
| `openai-curated-remote` | 40 |
| `openai-primary-runtime` | 6 |

## Canonical content fingerprint

SHA-256 over sorted relative paths and complete file bytes (excluding .DS_Store), scoped to canonical skill directories. This is audit evidence, not a published release hash.

`c2828967745294476e2f9122eaff1ec00a2e5d48ee15696fae69b6f4aff5c9a0`
