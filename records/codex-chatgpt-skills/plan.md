# Personal skills migration to Codex and ChatGPT

Date: 2026-12-06.
Status: **implemented and verified within the evidence boundaries below; submitted in [PR #2](https://github.com/kalambet/skills/pull/2)**. Approval includes private uploads, local cleanup, automatic-import shutdown, and plugin mode for Codex desktop/CLI.
Research: [research.md](research.md), accepted by the user.
Inventory: [inventory.md](inventory.md).

## Outcome

Keep one vendor-agnostic source for personal skills in this repository. Produce two private Codex/ChatGPT plugins from that source, install and verify them, then clean redundant local installations without removing vendor plugins or breaking other harnesses.

The final baseline will contain **38 skills and 23 role prompts**. The engineering plugin will expose **37 skills**; the learning plugin will expose **one skill**. Role prompts will be supporting resources, not 23 additional alias skills.

Approval of this plan authorizes the scoped source edits, package creation/private upload, installation, reversible configuration changes, and exact cleanup targets below. It does not authorize public plugin publication, workspace-wide sharing, deleting Claude's originals, modifying lesson data/schedules, or unrelated settings.

## Decisions for approval

1. **Keep the existing source layout.** `skills/` and `prompts/` remain authoritative. Add a small OpenAI adapter/package builder; do not replace the repository with an OpenAI plugin tree.
2. **Publish two private plugins.** `kalambet-engineering` and `kalambet-learning`, initially version `0.1.0`. Separate learning because it needs private personal configuration and a lesson source.
3. **Use one active source per personal skill in Codex desktop/CLI.** Prefer the installed private plugins after discovery is verified. Disable the corresponding canonical file paths only in Codex; the files remain available to other harnesses.
4. **Stop automatic Claude imports before removing their duplicates.** Use Codex Settings → Import to turn automatic updates off. Keep the 20 existing vendor packages installed/enabled. This also stops their automatic refresh from Claude; future vendor refreshes must use a supported, selected import/update rather than “import everything.” No documented persistent per-skill exclusion has been found.
5. **Clean real directories using reversible, scoped operations.** Archive the ignored repository `skills/synced/` outside discovery; use supported uninstall operations for the 61 personal imported plugins after replacement validation. Preserve actual Claude sync, system skills, vendor packages, and the 23 native Codex agent files.
6. **Preserve native agents without adopting their files silently.** Workflows explicitly load current packaged role/skill guidance. Managing those existing TOML files through a new ownership system is deferred; the cloud workflow must work with a suitable generic subagent when a native role is unavailable.

**Client trade-off:** this plan selects plugins for Codex desktop/CLI and supported ChatGPT cloud surfaces. Global Codex path exclusions can also hide these standalone skills in Codex IDE, which currently lacks plugin support. Retain the canonical files and provide a documented, reversible standalone-mode switch that disables these two plugins locally and re-enables the exact canonical paths. Do not promise simultaneous automatic desktop/plugin and IDE/standalone selection. If IDE must work concurrently without switching, annotate this decision before approval; that requires a separately verified client-specific configuration boundary.

## Source, output, and ownership

| Location | Ownership and proposed treatment |
| --- | --- |
| Repository `skills/` | 38 canonical, portable skills and their resources |
| Repository `prompts/` | 23 canonical roles; remove false assumptions about preloaded skills |
| Repository `adapters/openai/` | Target configuration, execution guidance, and package metadata only |
| Repository `scripts/build_skill_packages.py` | Deterministic package creation/validation; no publishing, credential access, or home-directory cleanup |
| `~/.local/share/agent-skills/build/openai/` | Generated package directories and ZIPs; outside all skill discovery roots |
| `~/.config/agent-skills/private/learning/` | Private profile/configuration retained locally and included only in the private learning package |
| `~/.local/share/agent-skills/migrations/<migration-id>/` | Local backup archives, hashes, exact setting changes, and plugin/release identities |
| Repository migration records | Reviewed plan, redacted outcome, verification results, and PR description |
| Actual `~/.claude/skills/synced/` | Provider-owned source for Claude; unchanged |
| `~/.codex/skills/.system/` and vendor caches | Provider-managed; unchanged by cleanup |
| `~/.codex/agents/*.toml` | Existing native role adapters; preserve all 23 |

Keep output directories and backups outside `~/.agents/skills`, `~/.codex/skills`, and plugin cache roots. No symlink back to an archive. Private settings, full home configuration backups, account identifiers, and lesson content must not enter Git or the engineering archive.

## Canonical changes

### Adopt the four custom-only skills

Import from the original custom skill copies after comparing them with the current cache/snapshot. Record source hashes and preserve meaningful changes rather than choosing the newest timestamp blindly.

| New canonical path | Treatment |
| --- | --- |
| `skills/ansible-spec/SKILL.md` | Keep requirements/spec/security review; replace model/tool syntax and `$ARGUMENTS` with the user's current request |
| `skills/ansible-implementation/SKILL.md` | Preserve approved-spec and implementation gates; bounded specialist review with explicit briefs |
| `skills/ansible-review/SKILL.md` | Preserve diff scoping and severity; GitHub posting remains explicitly requested, never automatic |
| `skills/grade-lesson/SKILL.md` | Portable grading, source discovery, conflict checks, and single-writer rules; separate private profile/location data |

Put Ansible role briefs in `skills/ansible-*/references/` where needed. Use the existing task briefs to dispatch general agents; do not invent unavailable registered agent types or add a new role framework. The spec skill must still obtain human review, and implementation must still require the approved repository plan where applicable.

For lesson grading, preserve the current pedagogical preferences in the private overlay. Resolve the vault or connected lesson source at runtime. If the necessary source is unavailable, state that fact; do not claim a grade was persisted or that a lesson automation will act. No schedule is created or migrated.

### Make existing workflows portable

Modify the four language-team skills, `feature-team`, and `system-design-team` as needed to state capabilities rather than vendor tool names. Preserve independent reviewers, context isolation, persistent participants, explicit disagreements, and human approval gates. Stage work within the actual concurrency limit; cap `feature-team` review iterations at three, reporting unresolved findings.

Example canonical replacement:

```markdown
Before beginning, each specialist must resolve and read its named skill and
the references needed for the task, then confirm what it read. Use the active
harness's supported skill-loading or file-reading capability.

Continue later rounds with the same specialist when its context must survive.
Give a fresh reviewer only the changed files/diff and the review instructions.
If isolated delegation is unavailable, report that limitation; do not claim
that sequential personas constitute independent review.
```

Replace the twelve language-role assertions that a skill “is loaded” with explicit loading instructions in `prompts/{python,rust,typescript,solidity}-{architect,developer,reviewer}.md`. Review other prompt bodies for the same assumption; edit only demonstrated instances.

Keep vendor names when they are domain facts or attribution. Do not globally replace Claude with Codex, CLAUDE.md with AGENTS.md, or model/tool names in unrelated examples. The canonical `pickup` and `warp` instruction-file handling is already preferable to the broken snapshot; retain it unless a specific portability issue remains.

## OpenAI adaptation and packaging

### Configuration and package layout

Add `adapters/openai/packages.yaml` with explicit package membership and role-resource dependencies. This is a target configuration, not part of portable SKILL.md frontmatter. Use explicit skill lists, not recursive collection of every discovered SKILL.md.

Illustrative configuration shape; the implementation will expand the engineering list to all 37 reviewed names:

```yaml
version: 1
packages:
  kalambet-engineering:
    version: 0.1.0
    skills: [ai-dev, apple-dev, research, plan, implement] # complete allowlist in implementation
  kalambet-learning:
    version: 0.1.0
    skills: [grade-lesson]
role_resources:
  python-team: [python-architect, python-developer, python-reviewer]
  ai-dev: [ai-architect, ai-apple-engineer]
```

Add `adapters/openai/execution.md` and a private-configuration example without personal values. The package builder copies complete selected skill directories, adds target execution references, and copies required role bodies into consuming skills' `references/roles/`. Generated resource copies do not create extra discoverable skill names.

Every relevant skill must link to the generated resources it needs. Domain entry points must make all 23 roles reachable, including `full-reviewer` through the review workflow and the specialist roles through their domain skills. Keep companion skills within the engineering package so skill-name resolution does not depend on a second plugin.

```text
kalambet-engineering/
  plugin.json
  skills/
    python-team/
      SKILL.md
      references/openai-execution.md
      references/roles/python-architect.md
      references/roles/python-developer.md
      references/roles/python-reviewer.md
    ... 36 other skill directories with their resources
```

Use the portable manifest with OpenAI presentation in its extension:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "kalambet-engineering",
  "version": "0.1.0",
  "description": "Personal engineering workflows and specialist guidance.",
  "extensions": {
    "com.openai": {
      "interface": {
        "displayName": "Kalambet Engineering",
        "shortDescription": "Personal engineering skills"
      }
    }
  }
}
```

Create the analogous learning manifest. Omit unneeded MCP servers, hooks, product restrictions, icons, app dependencies, and fixed model choices. Add optional `agents/openai.yaml` only where a documented setting is actually needed; do not create metadata solely for appearance.

### Execution contract

The adapter instructs the assistant to inspect the tools actually available. In this desktop harness, delegation can map to native collaboration operations; other surfaces may use different tools or lack them. Never assume a fixed tool namespace works in every ChatGPT instance.

Use native specialist agents where available, explicitly requiring them to read the current package role/skill resources. Otherwise supply that role brief to an available generic subagent. Preserve fresh reviewer context and persistent participants when required. Read-only instructions are behavioral constraints unless the target proves enforcement. Cloud availability does not imply shell access, a checked-out repository, Xcode, Ansible hosts, or the user's vault.

### Builder behavior and provenance

Provide a narrow interface such as:

```shell
uv run --script scripts/build_skill_packages.py adapters/openai/packages.yaml \
  --output ~/.local/share/agent-skills/build/openai
```

Use YAML as the configuration source, with explicit arguments/environment overrides for output/private-config locations. The builder must:

- Reject duplicate names, missing role/skill dependencies, missing references, path traversal, and symlinks escaping the source package.
- Package only the approved skills/resources; exclude `.git`, `synced`, caches, backups, unrelated configs, and lesson files.
- Keep normative content intact except for declared target additions. Parse and validate JSON/YAML rather than substituting strings globally.
- Produce reproducible archive contents for the same input/version and a local build manifest with source revision, exact file hashes, package hashes, and included entry points.
- Validate the final archive, including hidden files and reference closure. A missing learning private overlay fails the learning build explicitly while allowing engineering validation to proceed.
- Never write into plugin caches or change installation settings.

## Exact local cleanup

### Stop the process that recreates copies

Use the documented Import settings UI to turn off automatic updates. Verify the setting and leave the actual Claude sources untouched. Do not write undocumented import keys as a new adapter contract. Check for any other writer of repository `skills/synced/` using targeted configuration evidence; do not sweep unrelated home files or logs.

If a separate writer cannot be identified, preserve its data in a hash-verified archive, relocate the snapshot, and require restart/refresh checks. If it returns, report cleanup as incomplete and resolve its producer before claiming success.

### Select one Codex skill source

After the private plugins are installed and read successfully, add exact-path exclusions for the 38 canonical skills in Codex configuration. Use the path spelling actually exposed by discovery; test symlink versus resolved-path behavior. Do not disable by name, which can hide the private replacement too.

```toml
[[skills.config]]
path = "/Users/peter/Developer/src/github.com/kalambet/skills/skills/python-team/SKILL.md"
enabled = false
```

Preserve unrelated configuration and existing rule order. Capture only inserted/modified entries in the migration record so rollback does not overwrite later user edits. Detect conflicting project overrides. A standalone-mode procedure must restore these exact files and disable the two local plugin activations; verify that this is supported before documenting it as working. If plugin activation cannot be controlled per client, record the IDE limitation rather than silently claiming an available fallback.

### Retire redundant imported personal plugins

The exact allowlist is the union below, each suffixed with **`@claude-cowork`**. It contains 61 identities; do not infer targets from `version: local` alone.

| Group | Exact plugin names |
| --- | --- |
| Existing personal skills (34) | ai-dev, apple-dev, apple-reviewer, distributed-systems-architecture, feature-team, implement, librarian, llm-system-architecture, ml-reviewer, oracle, pickup, plan, pr-review, python-architect, python-developer, python-reviewer, python-team, research, research-plan-implement, rust-architect, rust-developer, rust-reviewer, rust-team, solidity-architect, solidity-developer, solidity-reviewer, solidity-team, system-design-team, typescript-architect, typescript-developer, typescript-reviewer, typescript-team, warp, web3-architecture |
| Additional personal skills (4) | ansible-spec, ansible-implementation, ansible-review, grade-lesson |
| Exported role aliases (23) | ai-apple-engineer, ai-architect, apple-engineer, apple-reviewer-agent, distributed-systems-architect, full-reviewer, librarian-agent, llm-system-architect, ml-reviewer-agent, oracle-agent, python-architect-agent, python-developer-agent, python-reviewer-agent, rust-architect-agent, rust-developer-agent, rust-reviewer-agent, solidity-architect-agent, solidity-developer-agent, solidity-reviewer-agent, typescript-architect-agent, typescript-developer-agent, typescript-reviewer-agent, web3-architect |

First back up the exact installed personal package files and their state. Before uninstalling anything, prove a supported restore/install path from the backed-up package format and record its exact recovery selector and prior enabled state. If the original marketplace source would disappear with its cache, provide a recovery marketplace outside the cache; a byte archive alone is not sufficient rollback evidence. Then disable these identities, verify replacement discovery, and uninstall them with the supported plugin tool or exact CLI selector:

```shell
codex plugin remove python-team@claude-cowork --json
```

Use the desktop plugin tool when available and sufficient. Do not delete the whole marketplace or hand-edit cached plugin files. Uninstall must remove the selected cache through its supported ownership mechanism; if residual files remain, record them and resolve ownership rather than using a blanket directory deletion.

Keep these 20 vendor plugins installed/enabled: apollo, bio-research, brand-voice, common-room, cowork-plugin-management, customer-support, data, design, engineering, enterprise-search, finance, human-resources, legal, marketing, operations, osint-due-diligence, product-management, productivity, sales, slack-by-salesforce. Also preserve OpenAI system/runtime/curated plugins and other installed marketplace plugins.

### Clean the repository discovery tree and legacy commands

- Archive the entire ignored repository `skills/synced/` tree, including its manifest, outside discovery after all unique personal content is adopted. Verify hashes before and after relocation. Remove only the original snapshot from active discovery; do not touch `~/.claude/skills/synced/`.
- Stop generating Codex's three legacy prompt wrappers by removing only the Codex entry in `command_directories`. Retire `~/.codex/prompts/{research,plan,implement}.md` only if their hashes match the existing ownership manifest and the replacement skills have passed invocation checks. Back up these files; preserve unrelated custom prompts.
- Preserve native Codex agent TOMLs. A role and its companion domain skill are different capabilities; do not remove one because their names are similar.
- Keep a single dated backup set in the migration directory. No permanent purge is part of this migration, and no backup may be discoverable as an active skill.

## Files and tools to change

| Repository path | Planned change |
| --- | --- |
| `skills/{python,rust,typescript,solidity}-team/SKILL.md` | Capability-based loading, messaging, context, and review requirements |
| `skills/feature-team/SKILL.md` | Capacity-aware staging and bounded review |
| `skills/system-design-team/SKILL.md` and relevant references | Portable role/resource resolution where needed |
| Four new skill directories listed above | Adopt personal workflows and portable resources |
| `prompts/{python,rust,typescript,solidity}-{architect,developer,reviewer}.md` | Replace false preloaded-skill assertions |
| `adapters/openai/packages.yaml`, `execution.md`, `learning.example.yaml` | Target membership, dependencies, execution mapping, and private-config schema example |
| `scripts/build_skill_packages.py` | Offline build, archive/resource validation, and reproducible local manifest |
| `scripts/test-skill-packages.sh` | Isolated positive/negative packaging fixtures |
| `scripts/generate_adapters.py` | Scoped target selection for safe Codex legacy-command retirement; preserve unrelated ownership entries; nested skill-tree validation |
| `scripts/sync-adapters.sh` | Forward the documented target selector without changing default behavior |
| `scripts/test-adapters.sh` | Fix stale text checks with explicit fidelity fixtures; test scoped cleanup and preservation of other targets |
| `adapters.yaml` | Remove only Codex legacy command output; retain other harness mappings |
| `README.md`, `harness-instructions.md`, `.gitignore` if needed | Source/output contract, build/update/rollback procedures, import policy, and evidence boundaries |
| `records/codex-chatgpt-skills/` | Checklist progress, redacted verification/release record, Markdown PR description |

Scoped generation must merge the existing ownership manifest: retain all unselected entries, and inspect/delete stale files only inside the selected target's namespace. A Codex-only cleanup must not apply the pre-existing Claude drift or modify Junie/OpenCode files. Exercise this with fixtures before touching installed paths.

Do not modify the user's existing AGENTS.md changes. Do not add a blanket permission exception, rewrite every domain skill, repair unrelated harness schemas, or add CI publishing in this change.

## Implementation checklist and verification gates

Execute issue by issue after approval. Mark an issue complete only when its stated checks pass; preserve failed checks and external limitations in the record.

### 1. Establish the migration baseline

- [x] Create/use `codex/personal-skills-cloud` without discarding the user's existing changes; inspect branch ancestry before choosing the PR base.
- [x] Re-read current inventories and collect exact content hashes, symlink targets, enabled states, and existing private plugin identities.
- [x] Create the one local backup/migration record; exclude it from Git and packages.
- [x] Record all 61 removal candidates and all preserved vendor/native-role identities; reject unexpected inventory changes.
- [x] Prove supported restoration from the backup package format, including any needed local recovery marketplace; record exact selectors and enabled states before allowing uninstall.
- [x] Confirm the Import UI control and record the selected client/IDE trade-off.

**Gate:** every candidate has a proven source/backup and a named replacement; no settings changed yet.

### 2. Normalize the portable baseline

- [x] Adopt and adapt the three Ansible workflows with explicit specialist briefs.
- [x] Adopt generic lesson grading and extract the existing private calibration/configuration locally.
- [x] Update team capability requirements and twelve role loading assertions.
- [x] Preserve review boundaries, research/plan approval gates, grading write ownership, and optional GitHub-posting authorization.
- [x] Validate exactly 38 canonical entries and all source resources in an isolated tree without synced output.

**Gate:** no vendor-specific invocation mechanics or private vault/profile values remain in newly portable source; domain facts and provenance are preserved.

### 3. Build and validate the two packages

- [x] Implement YAML membership/dependencies, target execution references, and the deterministic builder.
- [x] Package 37 engineering skills and one learning skill, with every required resource and all 23 role bodies reachable.
- [x] Parse manifests/frontmatter and check package names, versions, unique names, and archive paths.
- [x] Add positive/negative fixtures: missing resources/dependencies, duplicate names, escaping paths/symlinks, accidental synced/vendor inclusion, absent private overlay, and deterministic rebuilds.
- [x] Verify that references still resolve with the source checkout unavailable and that engineering contains no private learning configuration.
- [x] Correct existing stale adapter tests using fixtures that prove body fidelity; run the full fixture suite to expose later failures.

**Gate:** both final archives pass validation; a deliberate missing-resource fixture fails; identical inputs produce identical package contents/hashes.

### 4. Publish privately and install the replacement

- [x] Search existing private plugins and consult the migration record before creating anything; reuse exact stored identities on a rerun.
- [x] Upload each final archive with Plugin Creator. No placeholder plugin or throwaway connectivity upload.
- [x] Record plugin URL, ID, returned scope, release ID, version, and package hash. Verify PRIVATE visibility and absence of added sharing.
- [x] Read back the full file inventory and any ingestion diagnostics; verify 37/1 skill entry points. Compare every authored file's bytes/hash against the build manifest, paginating file reads or retrieving the owned archive as needed. Explain any backend-generated metadata separately; sample reads alone do not prove complete integrity.
- [x] Confirm installation/enabled state separately from creation; install through the supported flow if necessary.
- [x] In a fresh local session, read an ordinary skill, a referenced domain skill, a team role resource, and the learning skill without writing lesson data. Before cleanup, use exact plugin-qualified identities and returned resource paths; bare names can select the old copy and produce a false pass.
- [x] On a genuinely separate accessible ChatGPT instance, resolve both plugins and representative resources. If that requires user interaction, finish all independent work and report this verification as pending.

**Gate:** creation, installation, file integrity, and cross-instance discovery are separate recorded results. Do not equate upload success with completion. Defer retirement of a predecessor whose replacement is not verified.

### 5. Cut over and clean local directories

- [x] Disable automatic imports through Settings → Import; preserve vendor installations.
- [x] Add only the exact canonical-path exclusions needed for Codex's selected plugin mode.
- [x] Disable the 61 personal imports and verify a fresh catalog before uninstalling them.
- [x] Uninstall only the approved 61 identities through the supported plugin interface, with resumable per-item outcomes.
- [x] Move repository `skills/synced/` to the verified external backup; preserve the actual Claude tree.
- [x] Retire only the three manifest-owned Codex prompt wrappers through scoped generation.
- [x] Verify one active copy of each of the 38 personal skills, 23 preserved native agents, all 20 retained vendor packages, and unchanged system/runtime plugins.
- [x] Restart/refresh and repeat the discovery check to ensure imports/snapshots are not recreated.
- [x] Verify the documented standalone switch where supported, then return to the approved plugin mode.

**Gate:** no nested synced snapshot in the canonical discovery tree, no obsolete personal import directories after supported uninstall, no duplicate personal skill activations, and no vendor/native-role loss. Report any unsupported client-specific fallback explicitly.

Implementation note: standalone selection uses verified exact-path skill overrides;
local remote-plugin enable flags were ineffective. Web evidence covers discovery
and rendering; see verification.md for runtime and preview limitations. Engineering
finished at 0.1.2 after a reviewed target fix and preserved account presentation.

### 6. Document, review, and submit

- [x] Update source/build/update/cleanup documentation and versioned validation evidence.
- [x] Run packaging and adapter fixture tests, applicable Python formatting/type checks, and `git diff --check`; add focused typing configuration if new scripts need it.
- [x] Run the appropriate read-only setup checks; separate known unrelated Claude/Junie/OpenCode drift from this migration's acceptance results. Do not apply a global bootstrap to fix unrelated state.
- [x] Review the final diff and staged files for unintended source/private-data changes; preserve the original AGENTS.md diff outside the commit.
- [x] Write `records/codex-chatgpt-skills/pr-description.md`, commit only migration files, verify the remote default branch, push the non-default branch, and open a PR.
- [x] Re-run the migration in check/dry-run form: no extra cloud plugin, backup, exclusions, or removal actions should be proposed.
- [x] Report both private plugin links, the PR, selected local source, preserved vendor state, and any unverified surface.

**Gate:** local results and cloud results are evidenced independently; the task is not “fully verified” while required cross-instance checks remain pending.

## Recovery and subsequent updates

Keep a local migration manifest with original paths/hashes, backup paths, exact setting entries and prior values, package hashes, plugin IDs, release IDs, and per-operation status. This is operational state, not portable source. Guard every repeat operation against current content changes.

If cutover fails, restore only this migration's exclusions/enabled states, reinstall archived personal packages using the proven supported recovery selectors, recover the synced snapshot to its recorded path when safe, and restore the three prompt wrappers only when their destinations are unchanged. Do not hand-copy packages into a managed cache or blindly overwrite the complete Codex config or newer files. Restoring import automation must also warn that it can recreate the old copies.

For future releases: edit canonical source or the relevant adapter, rebuild and validate, then update the same cloud plugin ID using its observed current release as a guard. Account updates overlay files, so explicitly remove obsolete paths and verify the resulting inventory. On uncertain creation/update outcomes, inspect current account state before retrying. Save accepted release IDs; never infer identity from display name alone.

Longer-term repository-backed cloud sync can replace manual upload if the account supports it. It is not required for this first private migration and will not be added speculatively.

## Approval

Review or annotate the decisions, especially automatic-import shutdown, private learning configuration, and the desktop/CLI versus IDE source choice. After explicit approval, execute the checklist without further routine confirmation; request input only for a material new conflict or an unavailable required account/UI action.
