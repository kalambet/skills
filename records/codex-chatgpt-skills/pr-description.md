## Change

Personal skills were discovered through canonical sources, a nested synced snapshot,
and imported alias plugins at the same time. Keep a portable baseline of 38 skills
and 23 role prompts, and build two explicit OpenAI distributions: 37 engineering
skills and one grading skill with a private overlay outside Git.

Add deterministic package/resource validation, capability-based team instructions,
portable Ansible and grading workflows, and scoped Codex adapter retirement. The
package builder never publishes or changes home configuration. Operational cleanup
used supported plugin removal and exact-path exclusions; vendor packages, native
agents, system skills, and actual Claude sync were preserved.

## Validation

- 15 package tests; full adapter behavioral suite; Ruff lint/format; strict mypy.
- Independent Python review: LGTM; architecture review: DESIGN-CONFORMS.
- Complete private-release readback; fresh read-only Codex resource smoke check;
  separate ChatGPT web discovery/rendering; 38 unique active personal skills.
- All 20 imported vendor packages and 23 native agents preserved byte-for-byte.
- Scoped installed Codex adapter check passes; recovery installation exercised.

The full unselected-harness setup check still reports Claude/Junie/OpenCode adapter
drift, including outputs stale after the canonical role-text changes. No global
regeneration was applied. IDE use and full cloud workflow execution remain untested;
exact-path standalone selection was verified in the CLI. Private release IDs,
profiles, backups, and account-specific upload metadata are outside Git.
