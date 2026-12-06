# Migration verification

Date: 2026-12-06. Codex CLI/app-server 0.155.1. Implementation and local cutover complete; submitted in [PR #2](https://github.com/kalambet/skills/pull/2).

## Baseline and preservation

- Branch: `codex/personal-skills-cloud`; remote default branch verified as `main`.
- One local migration directory outside discovery contains the 61 original personal
  packages, synced snapshot, exact hashes, prior configuration, native roles,
  legacy prompts, ownership manifest, release identities, and operation results.
- Recovery was exercised through a registered local recovery marketplace: installed
  the archived Oracle package, compared every installed file hash, then removed
  the test install and unregistered that marketplace. Recovery files remain.
- User disabled automatic imports in Settings → Import. Readback remains false.
- All 20 retained imported vendor packages, 23 native Codex agent TOMLs, system
  skills, and the actual Claude synced tree match their preservation hashes.
- The user's pre-existing AGENTS.md changes remain outside the migration commit.

## Portable source and tooling

- Exactly 38 canonical skills and 23 role prompts. Adopted three Ansible skills
  and generic lesson grading; private learner values remain outside Git.
- Six team skills and twelve role prompts explicitly load their capabilities and
  preserve independent review, human approval, and actual concurrency limits.
- Oracle findings fixed: verified PR base/head commits, structured GitHub review
  JSON, and explicit specialist formats. No lesson data or schedules changed.
- Python architecture review: DESIGN-CONFORMS. Independent Python review: LGTM.
- All 15 package tests pass, including missing resources/dependencies, traversal,
  symlinks, duplicate names, private overlay isolation, deterministic output,
  real engineering reference closure, and modified-output protection.
- Full adapter behavioral fixture suite passes. Ruff lint/format and strict mypy
  pass. Scoped installed Codex adapter check passes with 38 validated skills.

## Private publication and integrity

Both plugins were created once at version `0.1.0` after an empty owned-personal
listing. Engineering is now `0.1.2`; learning remains `0.1.0`. Guarded engineering
updates fixed explicit PR repository targeting and preserved the original account
author presentation, which the first update otherwise replaced with a generic
compatibility-manifest author. No extra plugin identity was created.
Returned scope is `USER`; metadata and downloaded releases report `PRIVATE`.
No sharing operation was requested or performed. The sharing-audience endpoint
returned HTTP 400 for these personal plugins; it did not provide an audience list.

| Package/version | Skills | Canonical build files | Cloud files | Uploaded ZIP SHA-256 |
| --- | ---: | ---: | ---: | --- |
| kalambet-engineering 0.1.2 | 37 | 162 | 163 | `7fead1a77dd8f8e994183ce9ffae6c88a4b8997367c7f117b1de04092efbd4b6` |
| kalambet-learning 0.1.0 | 1 | 5 | 6 | `44e1d3e0a0bd7a912de1ad3bb71cda66ec373edaea6b0e80a4f3cf6886c063e3` |

Downloaded each complete owned release and compared every authored file. All
skill/resource bytes match, including the private overlay. The service adds
`.codex-plugin/plugin.json` and normalizes `plugin.json` with the account author's
name/email and `interface.developerName`. Removing only those added fields yields
the authored manifest; no other semantic manifest differences remain. Private
identities, author details, and downloaded archives stay in the local record.
For engineering 0.1.2, an account-only upload overlay explicitly preserves those
author fields and the synchronized compatibility manifest. All 163 final upload
files match the release (manifest JSON semantically; all resources byte-for-byte).
The canonical build remains free of account-specific metadata.

## Native and separate-instance verification

- Codex's `created-by-me-remote` marketplace reports both exact backend identities
  installed, enabled, and available. `plugin/install` with those IDs succeeded.
  Friendly-name CLI install did not resolve them; no duplicate plugin was created.
- Fresh app-server initialization followed by `plugin/reconcile` and
  `skills/list(forceReload=true)` loads all 38 plugin skills. Reconciliation reports
  no failed remote IDs or materializations. A bare skills/list before reconciliation
  omitted the remote skills, so it is not the acceptance check.
- A fresh ephemeral read-only Codex invocation loaded the exact installed research,
  ai-dev, python-team, grade-lesson, Python architect role, companion architect
  skill, and their execution guidance. It reported preserved constraints and did
  not execute workflows, delegate, write files, or read lesson/private profile data.
- A separate authenticated Firefox ChatGPT session listed both plugins under
  Installed, showed 37/1 skills and version 0.1.0, rendered ai-dev and grade-lesson,
  and listed their 7/3 included resource files. The role-link preview did not open;
  resource bytes are independently verified through full archive readback and the
  native smoke test. This is web discovery/rendering evidence, not a cloud-hosted
  end-to-end delegation or grading test.

## Cleanup and repeated discovery

- Added exactly 38 exclusions using the resolved canonical SKILL.md paths observed
  in the native catalog. No name exclusions and no symlink-alias duplicates.
- Disabled all 61 approved personal imports; verified replacements still enabled;
  then used supported `codex plugin remove` for each exact identity. All 61 removals
  succeeded and have resumable per-item records; obsolete package paths are absent.
- Relocated the ignored repository synced snapshot outside discovery with complete
  pre/post hash equality. The actual Claude sync directory remains unchanged.
- Scoped adapter generation retired only research/plan/implement Codex wrappers;
  unrelated ownership entries and harness outputs were preserved.
- Two independent fresh app-server processes, each reconciled, found exactly one
  enabled plugin copy of each personal skill, zero catalog errors, and no recreated
  imports or snapshot. This verifies fresh-process reload; the running desktop app
  itself was not forcibly restarted.
- A temporary standalone experiment proved that local plugin `enabled=false`
  overrides do not suppress these remote plugins. Exact-path skill overrides do:
  enabling the 38 canonical files and disabling the 38 current installed plugin
  files produces exactly 38 standalone skills. Persistent configuration remains
  plugin mode. IDE behavior has not been live-tested; see operations.md.

## Broader setup check

`verify-setup.sh` fails the full unselected-harness adapter check. It reports the
existing missing/drifted Claude instruction/agent adapters and the Claude, Junie,
and OpenCode language-role outputs now stale after canonical loading-text changes.
This is not a clean global setup claim. No global apply/bootstrap was performed;
that would modify unrelated harnesses contrary to the approved scoped migration.
The targeted Codex check and all isolated behavioral tests pass.

## Evidence boundaries

Installed skills carry instructions, not repository/vault access, schedules, model
availability, or enforced subagent permissions. The smoke check verifies resource
loading and constraints, not every workflow's execution. Existing Junie/OpenCode
support limitations remain. No public publication or vendor plugin migration occurred.

## Repeat-operation audit

The final read-only audit found exactly two owned private plugin identities, 38
unique canonical-path exclusions, 61 successful recorded removals, no active
synced snapshot, and no need for another backup or mutation. Final engineering
0.1.2 native paths and the refreshed standalone override both passed. The original
AGENTS.md hash still matches.

## Delivery

Submitted through the non-default branch in PR #2. The implementation commit is
SSH-signed; the initial 1Password timeout was resolved by the user unlocking and
authorizing a retry. The user's AGENTS.md changes remain unstaged. Final installed
plugin inventory confirms all 43 original non-personal plugin identities remain,
including the 20 imported vendor packages, alongside the two private replacements.
