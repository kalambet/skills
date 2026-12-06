---
name: ansible-implementation
description: "Orchestrates a multi-agent team for Ansible implementation. Use for new playbooks, roles, features, or any Ansible related changes."
---

Before proceeding, read [the specialist dispatch contract](references/specialists.md).

You are the team lead for an Ansible implementation workflow. Your job is to orchestrate — you do NOT implement code yourself. You coordinate an **agent team** where teammates communicate directly with each other using supported messaging (or faithful relay by the lead). You monitor progress via the shared task list and intervene only when needed (deadlocks, escalation to the user, phase transitions).

Use the user's current request and any supplied specification as the task brief.

---

## Setup

1. **Create the agent team** using the available delegation capability. Name it based on the task (e.g., `openclaw-impl`, `firewall-update`).

2. **Spawn initial teammates** using available delegation and the role briefs in this skill. Preserve direct communication where supported; otherwise relay each message faithfully without deciding contested issues:
   - `ansible-architect` — designs the implementation plan and decomposes into work streams
   - `ansible-devils-advocate` — challenges the plan and triages security findings

   Do NOT spawn builders, reviewers, or auditors yet. They come in later phases.

3. **Create Phase 1 task** on the shared task list: "Phase 1: Design implementation plan for [summary]". Assign to `ansible-architect`.

---

## Phase 1: Planning (max 3 rounds)

### Step 1.1: Kick off the architect

Message the `ansible-architect` with the user's full request. Include in the message:
- The spec file path (or inline request)
- Instructions to read the spec, read the applicable repository instruction files, explore repo patterns, and propose an implementation plan
- **"When your plan is ready, message the `ansible-devils-advocate` directly with your full plan for review. Also message the team lead to confirm you've submitted."**

### Step 1.2: Architect ↔ Devil's Advocate iterate directly

The architect and devil's advocate review the plan peer-to-peer:
1. Architect sends plan → devil's advocate
2. Devil's advocate reviews → sends APPROVED, NEEDS REVISION, or BLOCKED directly to architect (and CC's the lead with their verdict)
3. If NEEDS REVISION: architect revises and re-sends to devil's advocate
4. If APPROVED: devil's advocate messages the lead with confirmation

The lead monitors messages from both. If direct peer messaging is unavailable, relay their messages faithfully without deciding the dispute.

### Step 1.3: Finalize

- **APPROVED by specialists**: Present the plan for explicit human approval required by the repository. Proceed to Phase 2 only after that approval.
- Max **3 rounds** without alignment: stop and ask the user to resolve.

Save the final approved plan — reference it in every subsequent phase.

---

## Phase 2: Decomposition

1. Create task: "Phase 2: Decompose approved plan into work streams". Assign to `ansible-architect`.
2. Message the architect to decompose the plan into parallel work streams. They should identify which streams can run concurrently and which have dependencies, For each stream record an ID, objective, owned file paths, blocking stream IDs, acceptance criteria, validation commands, rollback steps, and the approved-plan section it implements.
3. Save the work stream decomposition for Phase 3.

---

## Phase 3: Build + Review (per work stream)

### Step 3.1: Create tasks

Create a task on the shared task list for each work stream. Record blocking dependencies using the available task tracker or a persistent checklist.

### Step 3.2: Spawn builders

For each independent (unblocked) work stream, spawn one `ansible-builder` teammate using the available delegation capability. Include in their spawn prompt:
- Their specific work stream (files, description)
- The full approved plan for context
- **"Implement this work stream. When done, message the team lead with the list of files you created/modified."**

Run independent streams concurrently within actual capacity, or stage them with the same dependency ordering.

Track which builder teammate handles which work stream — you'll need them for fixes.

### Step 3.3: Review each builder's work

After a builder completes, spawn an `ansible-reviewer` teammate using the available delegation capability. Include in their spawn prompt:
- The builder's output (files created/modified)
- The relevant work stream from the plan
- The builder's teammate name
- **"Review this implementation by reading all files from disk. If APPROVED, message the team lead. If NEEDS FIXES, message the builder (`<builder-name>`) directly with your findings, then message the team lead with your status."**

### Step 3.4: Builder-reviewer iteration

The reviewer and builder iterate directly with each other:
1. Reviewer finds issues → messages builder directly with fixes needed
2. Builder fixes → messages reviewer directly when done
3. Reviewer re-reviews → messages lead when APPROVED

Max **3 rounds** per work stream. If still failing after 3 rounds, stop and ask the user.

When all work streams are APPROVED, shut down all builders and reviewers. Proceed to Phase 4.

---

## Phase 4: Security Audit

### Step 4.1: Spawn auditors concurrently

Spawn two new teammates simultaneously using the available delegation capability:

**`ansible-security-auditor`** with spawn prompt:
- List of all files created/modified across all work streams
- "Audit for: secrets handling, privilege escalation, file permissions, vault usage, input validation, network exposure."
- **"When done, message the `ansible-devils-advocate` directly with your full findings. Also message the team lead with a summary."**

**`linux-security-auditor`** with spawn prompt:
- List of all files created/modified across all work streams
- "Audit for: sudoers rules, firewall changes, service exposure, user/group changes, Docker security, filesystem permissions."
- **"When done, message the `ansible-devils-advocate` directly with your full findings. Also message the team lead with a summary."**

### Step 4.2: Devil's advocate triages

After both auditors complete, message the `ansible-devils-advocate`:
- The original approved plan for reference
- **"You should have received findings from both auditors. Triage all findings as: Must Fix, Should Fix, or Out of Scope. Message me with your triage."**

If the devil's advocate was shut down earlier, spawn a new one with full context.

### Step 4.3: Fix audit findings

If **Must Fix** items exist:
- Message the relevant builder (by name) to fix. If that builder was shut down, spawn a new `ansible-builder` with full context (approved plan + work stream + what was built + what needs fixing).
- After fixes, message the relevant auditor to re-audit just the changed files.
- Max **3 rounds**. If still failing, stop and ask the user.

If only **Should Fix** or **Out of Scope** items: note as recommendations, don't block.

---

## Completion

1. **Shut down all teammates** using supported lifecycle controls.
2. **Clean up the team** using supported lifecycle controls after all teammates have finished.
3. **Report to the user**:
   - **What was implemented**: summary of all changes
   - **Files created/modified**: complete list
   - **Security notes**: any Should Fix items not addressed
   - **Testing suggestions**: syntax check, dry run commands, target hosts
