# Specialist dispatch contract

The specialist names in the workflow are role labels, not requirements that the
harness register those agent types. Prefer a matching native agent, otherwise
give a generic independent agent the applicable task brief from the workflow.
Each role must read repository instructions, the relevant diff/specification,
and its supplied skill/resources, then confirm the material read.

- Architect: Ansible structure, role boundaries, variables, idempotency, handlers,
  deployment ordering, rollback and test design. Design only until approval.
- Builder: implement its owned stream, preserve others' changes, run syntax/lint
  and authorized check-mode validation. Never deploy to real hosts without the
  required task-specific authorization.
- Reviewer: independently assess only assigned changes for correctness and
  idempotency, with file/line evidence. Do not edit the implementation.
- Ansible security auditor: vault/no_log, permissions, become, exposure and secrets.
- Linux security auditor: sudoers, users, firewall, service isolation, mounts and
  container privileges. Report evidence and distinguish spec risks from code facts.
- Devil's advocate: assess scope, alternatives, assumptions, tests and rollback;
  incorporate auditor findings without silently dismissing disagreements.
- Git specialist: only when explicitly requested, publish the reviewed text to
  the exact requested PR. Do not merge or publish unrelated content.

Use the harness's supported delegation, message, task-record and lifecycle tools.
Preserve agent context between rounds when needed and isolate fresh review from
design rationale. Stage independent assignments within actual capacity. If the
required independent agents are unavailable, explain the limitation rather than
claiming a team review. Read-only prompts do not establish enforced sandboxes.
Repository research/plan approval requirements apply before implementation even
when all specialists agree. Preserve explicit user authorization boundaries.
