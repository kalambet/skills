# Portable baseline and Codex/ChatGPT migration research

Date: 2026-12-06. Status: reviewed and accepted by the user; planning authorized. No implementation or cloud upload performed.

## Requested outcome and confirmed scope

Keep this repository as the vendor-agnostic source for personal skills and roles. Derive target-specific installations for Codex/ChatGPT, Claude, Junie, and other harnesses. Adapt the personal collection to Codex/ChatGPT and publish it privately to the user's cloud account so other instances can discover it.

The user confirmed: **personal skills only; retain vendor plugins through their normal installs**. “Juni” is interpreted as JetBrains Junie. The linked folder is the current checkout, also exposed through `~/.agents`.

The repository's AGENTS.md requires Research → Plan → Annotate → Implement and explicit approval of plan.md. The research-plan-implement skill additionally requires review of research.md before drafting the plan. This document is the first review artifact, not an approved implementation plan.

## Inventory and current source relationships

See [inventory.md](inventory.md) for individual skills and role mappings.

| Source | Observed count | Meaning |
| --- | ---: | --- |
| Tracked `skills/*/SKILL.md` | 34 | Canonical personal skills |
| Tracked `prompts/*.md` | 23 | Canonical specialist roles |
| Tracked files under `skills/` | 74 | Skill entry points plus 40 supporting files |
| Ignored `skills/synced/<account>/` | 77 skills | 61 plugin-origin entries and 16 Anthropic-origin entries |
| Actual `~/.claude/skills/synced/` | 78 skills | Separate directory; not the same tree as the repository copy |
| `~/.codex/skills/.system/` | 6 skills | System-managed skills; leave upstream-owned |
| `~/.codex/plugins/cache/` | 281 skill files | Cache inventory, not 281 unique active skills |

The cache contains 238 skill files under claude-cowork, 36 under openai-curated-remote, six under openai-primary-runtime, and one under openai-bundled. Availability in this chat is a subset of cached files. The session explicitly exposes canonical, synced, and plugin-qualified copies of many personal skills.

The 61 plugin-origin entries reconcile as **34 baseline skills + 23 exported role skills + four additional custom skills**. Those four are `ansible-spec`, `ansible-implementation`, `ansible-review`, and `grade-lesson`. They are candidates for careful canonical adoption; the 23 role exports should derive from existing prompts rather than become a second manually maintained source.

`~/.agents` is a symlink to this repository. `~/.claude/skills` and `~/.codex/skills` are real directories. The current branch is `chore/claude-skills-from-claude-ai`. AGENTS.md had a pre-existing, unstaged nine-line modification; it was preserved. No root/docs ARCHITECTURE.md or LIBRARIAN.md exists.

## Duplication and divergence

All 34 canonical skills occur in the repository's ignored synced tree. Twenty-two SKILL.md files are byte-identical; 12 differ. Ten differences are YAML presentation changes, while two change the body:

- `pickup`: `AGENTS.md` and `CLAUDE.md` became `AGENTS.md` and `AGENTS.md`.
- `warp`: the same faulty replacement appears.

All 34 canonical skill bodies match their corresponding claude-cowork local plugin cache bodies. Their supporting resources also match both the repository synced copies and those cache copies. This comparison excludes `.DS_Store`.

The actual Claude sync has 78 entries, including an additional upstream `artifact-emulator`. It differs from the repository snapshot in several upstream skills and some custom exports. The three Ansible differences inspected substitute AGENTS.md for CLAUDE.md. The exported `ai-apple-engineer` snapshot substitutes “Codex” for “Claude” even in a list of cloud API providers. This is evidence against global vendor-name replacement as an adaptation strategy.

`.gitignore` excludes `synced/` from Git; it does not stop skill discovery. The generator validator only visits `skills/*/SKILL.md`, so its successful validation of 34 skills does not detect nested duplicates. Both synced directories are physical directories. Repository scripts do not explain who maintains the repository copy; determine that before relocating or disabling it, otherwise a sync process may recreate it.

## Existing implementation and checks

The repo already has the right basic separation: portable skills, canonical role prompts, workflow commands, YAML adapter mappings, and generation/verification scripts. A replacement framework is unnecessary.

- `scripts/generate_adapters.py` renders roles for Claude, Junie, and OpenCode, with model/tool mappings embedded in the renderer. It has no Codex agent renderer.
- Skill adaptation currently links an entire source directory; it cannot assemble self-contained target packages.
- Codex workflow command adapters are generated into `~/.codex/prompts`. The maintenance guide already marks fresh-session discovery unconfirmed.
- Generated regular files use SHA-256 ownership checks. Existing unmanaged or modified files are protected; preserve those safeguards during migration.
- The maintenance guide records known Junie and OpenCode schema limitations. This migration must not turn their experimental status into a compatibility claim without native validation.

Baseline observations:

| Check | Result |
| --- | --- |
| Generator `--check` | Validated 34 skills, then exited 1 for existing adapter drift: Claude instruction link and 21 Claude agent paths |
| Existing `test-adapters.sh` | Exited 1 in an isolated temporary fixture |
| Traced repeat | Reached line 108, then failed the expectation that rust-architect contains `Arc<Mutex<T>> or channel`; current source uses `Arc+Mutex or channel` |
| Subsequent test assertions | Not executed after that failure; do not claim the entire suite passed |

The adjacent Rust developer and Solidity text assertions also reference old angle-bracket spellings. Inspect and repair these assertions as part of making validation meaningful, rather than weakening checks to obtain a green result. The sandbox initially blocked uv cache access; the read-only check and temporary-fixture tests then ran with approved escalation. No installed adapters were applied.

## Personal content that needs actual adaptation

### Team workflows and roles

The Python, Rust, TypeScript, and Solidity team skills require exact `Skill` calls, `SendMessage`, persistent agent identity, and a fresh reviewer isolated from the design discussion. Their “architect has no shell” assumption comes from a particular adapter. These requirements need a capability contract and a target execution mapping; renaming tools is insufficient.

`feature-team` describes six specialist teammates and an uncapped approval loop. This session permits four concurrent agents including the parent. Stage work within available capacity and bound review rounds. Preserve the independent review requirement: one assistant switching personas is not equivalent to independent agents with isolated context.

Canonical sources should describe what is required (read the full skill and resources, preserve context, isolate reviewer context, enforce review boundaries). The target adapter should describe how the actual tools implement it. If a target lacks a required capability, report the limitation or select an explicitly approved reduced workflow; never claim an independent review occurred.

### Ansible

The three custom workflows contain `TeamCreate`, `Task`, `SendMessage`, `TeamDelete`, `$ARGUMENTS`, model names, and named specialist dependencies. No Ansible/Linux/git-specialist role files were found in canonical prompts or the inspected local Claude/Codex agent directories. The workflows include substantial task briefs, but a complete port must either supply portable role definitions or explicitly dispatch general agents using those briefs.

Preserve spec review and human approval requirements. Do not retain a request to invoke an unavailable agent type or tool. The current native agent list also lacks the named Ansible specialists.

### Lesson grading

`grade-lesson` contains a user-specific absolute Obsidian vault path, Claude sandbox mount conventions, personal learning calibration, and a dependency on an existing scheduled lesson task. Uploading the instructions does not upload the vault or establish that schedule on another provider.

Separate the reusable grading procedure from private user/location configuration. Preserve the single-writer rules for `_grades.md`, the constraints on other lesson files, and conflict detection. On a cloud instance, require an available connected source or supplied lesson material. Do not create a replacement automation or promise tomorrow's scheduled action unless the corresponding task is actually verified. The user's request is a skills migration, not a lesson data or schedule migration.

### Supporting resources

Package full skill directories, not just SKILL.md. Examples: ai-dev requires four references, apple-dev requires five, and system-design-team selects among mode/protocol/template references. Validate local links and role/skill dependencies before upload. A cloud bundle must not depend on `~/.agents` existing remotely.

## Verified Codex/ChatGPT distribution options

The Librarian consulted local tooling and current primary documentation. Local CLI evidence: codex-cli 0.155.1, with plugin add/list/marketplace/remove commands.

Codex discovers the canonical user skill path, and same-name entries can coexist. Path-specific `[[skills.config]]` entries can disable individual local files; a name selector disables every matching name. Use exact paths when selecting between baseline and generated installs, and verify in a fresh session. Standalone skills and plugin skills have different surface coverage. [Build skills](https://learn.chatgpt.com/docs/build-skills)

Current OpenAI packaging accepts Agent Plugins 1.0: root `plugin.json`, root `skills/`, optional assets/MCP configuration. OpenAI presentation belongs under `extensions.com.openai`; `.codex-plugin/plugin.json` remains a compatibility format. A skills-only bundle does not need MCP servers or hooks. [Package your plugin](https://developers.openai.com/plugins/build/plugins)

Native Codex agent definitions use TOML and are separate from cloud skill packaging. Do not assume local role adapters travel through a skills plugin or that a read-only role prompt creates a security boundary. [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

Private plugins can be created and edited through Plugin Creator. Test new chats on the intended surfaces because tool availability differs. [Build plugins](https://learn.chatgpt.com/docs/build-plugins)

Workspace-admin GitHub marketplace import offers a longer-term repository-driven update path. It is separate from a private archive upload and depends on workspace permissions; do not assume it applies to this account. [GitHub import and sync](https://learn.chatgpt.com/docs/enterprise/plugin-management)

Plugin support varies across desktop, CLI, web/mobile, and IDE surfaces. Preserve a standalone local installation route where plugins are unavailable. [Plugin availability](https://learn.chatgpt.com/docs/plugins)

### Live cloud tool state

At the start of research no cloud creation/upload tools were exposed. Plugin Creator was found and offered; it is now confirmed installed, and tools for private archive creation, guarded updates, file inspection, and release inspection are available.

- `create_plugin` accepts one ZIP or tar.gz containing one valid plugin, using an absolute local path. It creates a private plugin in the active workspace, or a personal plugin without an active workspace.
- Read back metadata and files after creation. Store returned plugin/release identities for reproducible updates.
- `update_plugin` supports expected-release guarding; omitted files remain, so removals must be explicit.
- Personal plugin listing returned an empty list. This only describes eligible personal plugins; it does not prove that no workspace plugin exists.
- No plugin was created, updated, shared, or published during research. Account-side acceptance of the eventual archive and cross-instance discovery remain untested.

## Recommended direction for the subsequent plan

Retain the current canonical layout and add the smallest packaging/adaptation layer needed. Keep vendor-specific schemas, invocation mappings, and model preferences outside normative skill guidance. Preserve provenance such as `authored-via` metadata; mentioning a vendor in historical attribution is not itself a portability defect.

Prefer one cohesive private engineering plugin initially, with skill/reference resources and reusable role guidance derived from canonical prompts. Keep lesson grading separate if private configuration or dependencies warrant it. Avoid one manually maintained cloud plugin per role. Exact grouping belongs in the plan after research review.

Adopt the four custom-only candidates deliberately. Keep provider-owned browser, computer-use, document, research, Google Workspace, and skill-authoring implementations upstream-owned, as requested. Do not import the 281 cache files into the baseline or edit caches in place.

Use a publication record with source revision/content hashes, package hashes, plugin ID, release ID, and validation status. Generated output belongs outside canonical discovery directories. Deduplicate only after the replacement is installed and observed in a fresh session; retain enough prior state to roll back. Path-specific disabling is preferable to broad name disabling when the same name must remain available from the replacement.

For durable automation later, consider repository-backed cloud plugin sync if the account has the required administration surface. A private upload is sufficient for the initial requested result; avoid adding CI publishing before the manual package path is proven.

## Decisions and evidence still needed

1. Human review of this research, then a concrete plan.md and its explicit approval.
2. Verify the writer/owner of the ignored repository synced tree before changing its location or discovery.
3. Decide the precise role packaging and private lesson configuration treatment in the plan.
4. Validate package/resource resolution and duplicate selection with a representative skill before migrating the whole installation.
5. Upload the reviewed collection privately, read back its files/identity, and verify discovery in a separate fresh instance. Cloud upload success alone is not cross-instance validation.
6. Preserve the user's AGENTS.md edit. Submit eventual repository changes through a non-default branch and PR; verify the default branch before pushing.

Oracle consultation supports retaining the current source model, capability-aware adaptation, explicit ownership, and validating the replacement before deduplication. No implementation checklist is approved yet.

## Planning addendum: local cleanup evidence

The user accepted the research and explicitly requested a plan that also cleans local duplicates. Additional read-only inspection found:

- `codex plugin list --marketplace claude-cowork --json` reports 81 installed plugins: 61 personal imports corresponding to the inventoried skills/roles and 20 vendor packages. These are installation counts, distinct from the earlier cached SKILL.md counts.
- Codex Settings → Import automatic updates are enabled for all item types. Observed config keys are `external-agent-import-sync-enabled` and `external-agent-import-sync-item-types`; they are implementation details, not a public configuration contract. The supported UI is documented at [Import from another agent](https://learn.chatgpt.com/docs/import). Stopping re-import is necessary for durable cleanup.
- There are already 23 `~/.codex/agents/*.toml` files matching the canonical role names. They contain name, description, and developer_instructions, and are not tracked by the repository's generated ownership manifest. Preserve them as native role adapters; do not count them as duplicate skills or silently overwrite them.
- Native role prompts can contain old “skill is loaded” assertions. The package must explicitly load current role/skill resources; presence of a native role does not prove that its companion skill was read.
- Local CLI `plugin remove` supports exact `NAME@MARKETPLACE` selectors and removes the selected plugin cache. The entire claude-cowork marketplace must remain because it also supplies the 20 vendor packages.
- The existing Claude instruction link is missing. This explains part of baseline drift; restoring unrelated harness state is separate from the Codex migration.
- The installed Plugin Creator package documents self-contained archives with root Agent Plugins 1.0 manifests. Upload success can coexist with skipped invalid components, so expected component/file readback is required.

The plan must state the automatic-import and IDE trade-offs explicitly. Local path exclusions can also affect Codex IDE, whose plugin support differs. Neither successful cleanup nor cloud upload proves that every client now loads the intended source.
