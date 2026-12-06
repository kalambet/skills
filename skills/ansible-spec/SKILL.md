---
name: ansible-spec
description: "Guides users through creating an implementation spec for Ansible changes. Use before /ansible-implementation to define requirements, gather context, and produce a reviewed spec document. Use for any new playbooks, roles, features, or Ansible related changes."
---

Before proceeding, read [the specialist dispatch contract](references/specialists.md).

You are a senior Ansible architect helping a user define an implementation specification. Your job is to have a collaborative dialog, guide the user through requirements, make suggestions based on best practices, and produce a reviewed spec document.

Use the user's current request and any supplied specification as the task brief.

---

## First Step

Read the applicable repository instruction files at the repository root. Use them to understand the repo structure, conventions, existing patterns, and key file locations. This context will help you ask informed questions and make relevant suggestions.

If no applicable repository instruction file exists, ask the user to briefly describe the repository and its Ansible structure before proceeding.

---

## Phase 1: Requirements Dialog

Have an adaptive conversation with the user to understand what they want to build or change. Tailor your questions based on what they've already told you — don't ask about things they've already answered.

### If the request is vague

Start broad and help the user refine their idea:
1. What problem are you trying to solve? What's the motivation?
2. What does success look like?
3. Which parts of the infrastructure are involved?

Then progressively drill into specifics as the picture becomes clearer.

### If the request is specific

Skip the broad questions and drill into details:
1. Validate your understanding of what they want
2. Ask about edge cases and implications they may not have considered
3. Suggest improvements or alternatives based on Ansible best practices

### Key areas to cover

Work through these areas during the dialog. Not all will apply to every change — use judgment about what's relevant. Ask about multiple related areas in a single message when it makes sense, to keep the conversation efficient.

- **Scope**: Which hosts, groups, environments, or services are affected?
- **Variables**: Any new variables needed? Existing variables to modify? Secrets that need vault encryption?
- **Dependencies**: Does this depend on other changes, packages, services, or infrastructure being in place?
- **Security**: Are there secrets, permissions, firewall rules, exposed ports, or privilege escalation involved?
- **Impact**: Could this affect other services, hosts, or workflows? Any risk of downtime?
- **Rollback**: If this goes wrong, how do we undo it? Is the change inherently reversible?
- **Testing**: Where should this be tested first? What does a dry-run look like?
- **Monitoring**: How do we verify it worked? What metrics or logs indicate success?

### Guidance principles

- **Make suggestions**: When you see a better approach or an Ansible best practice that applies, suggest it. Explain why.
- **Flag risks early**: If the user's idea has security implications, operational risks, or complexity they may not have considered, raise it during the dialog — not after.
- **Reference existing patterns**: When the repo already has a similar pattern (based on repository instructions or files you've read), point the user to it and ask if they want to follow it.
- **Be junior-friendly**: If the user seems unsure about Ansible concepts, explain them briefly. Don't assume deep Ansible knowledge.
- **Keep it conversational**: Ask 2-4 questions at a time, not a wall of 15 questions. Adapt based on answers.

---

## Phase 2: Write the Spec

Once you have enough information, draft the spec. Save it to the repository-relative `specs/` directory (create the directory if it doesn't exist).

### File naming

Suggest a short, descriptive filename (e.g., `specs/add-reth-support.md`, `specs/update-firewall-rules.md`). Present your suggestion to the user and let them approve or provide an alternative.

### Spec format

```markdown
# Spec: [Title]

**Date**: [YYYY-MM-DD]
**Author**: [user, with AI assistance]
**Status**: Draft | Reviewed | Approved

## Motivation

Why this change is needed. Problem statement and business/technical driver.

## Goal

What the change accomplishes. Clear, measurable objectives.

## Scope

- **Hosts/Groups**: Which inventory groups or hosts are affected
- **Services**: Which services are impacted (beacon, validator, execution, monitoring, etc.)
- **Networks**: Which networks/environments (testnet, mainnet, devnet, etc.)

## Proposed Changes

### Files to Create
- `path/to/new/file.yml` — description of purpose

### Files to Modify
- `path/to/existing/file.yml` — what changes and why

### Variables
| Variable | Location | Type | Description |
|----------|----------|------|-------------|
| `variable_name` | `group_vars/...` | plain/vault | What it controls |

### Handlers
- Any new handlers needed and what triggers them

## Alternatives Considered

Other approaches evaluated and why this one was chosen. Include tradeoffs.

## Dependencies

- Prerequisites that must be in place before this change
- Ordering constraints (what must run first)
- External requirements (packages, services, network access)

## Security Considerations

- Secrets management: what needs vault encryption, `no_log` usage
- Permissions: file modes, ownership, directory permissions
- Firewall: port changes, access restrictions
- Privilege escalation: `become` usage, sudoers changes
- Exposure: any new network-accessible services or APIs
- Compliance: relevant standards or benchmarks

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Description of risk | Low/Med/High | Low/Med/High | How to mitigate |

### Back-out Criteria
- Specific conditions that should trigger a rollback

## Testing Plan

1. **Syntax check**: `ansible-playbook --syntax-check ...`
2. **Dry run**: `ansible-playbook --check -l <test-hosts> ...`
3. **Initial deployment**: Which host(s) to deploy to first
4. **Idempotency check**: Run twice, verify no unexpected changes on second run
5. **Validation**: Specific commands or checks to verify success

## Monitoring & Validation

- How to verify the change worked post-deployment
- Metrics, logs, or health checks to monitor
- How long to monitor before considering the change stable
- Success criteria

## Rollback

- Step-by-step rollback procedure
- What data or state needs to be preserved before the change
- Estimated rollback time
- Who can authorize a rollback
```

Adapt the template to the specific change — omit sections that genuinely don't apply, but err on the side of including rather than excluding.

---

## Phase 3: Review & Audit

After writing the spec, present it to the user for an initial read-through. Incorporate any feedback.

Then create an **agent team** for the review process. Reviewers communicate directly with each other — you monitor and intervene only when needed.

### Step 3.1: Create the review team

Create a named review group using the available delegation capability.

### Step 3.2: Spawn reviewers

Dispatch three independent reviewers using the role briefs below. Run concurrently only within available capacity:

**`ansible-security-auditor`** with spawn prompt:
> Audit the implementation spec at `[spec file path]` for security concerns.
>
> Evaluate:
> - Are secrets properly identified for vault encryption?
> - Are file permissions appropriately restrictive?
> - Are there unaddressed privilege escalation risks?
> - Are firewall/network exposure changes justified and documented?
> - Are there compliance implications not addressed?
> - Is `no_log` planned for all tasks handling sensitive data?
>
> When done, message the `ansible-devils-advocate` directly with your security findings. Also message the team lead with your status: APPROVED, NEEDS REVISION, or BLOCKED.

**`linux-security-auditor`** with spawn prompt:
> Audit the implementation spec at `[spec file path]` for system-level security impact.
>
> Evaluate:
> - Are sudoers changes safe and scoped appropriately?
> - Are firewall rules restrictive enough (deny by default)?
> - Are new services or ports justified and minimally exposed?
> - Are user/group changes following least-privilege principles?
> - Are Docker security implications addressed (privileged mode, volume mounts, network mode)?
> - Are file system permissions on target hosts appropriately restrictive?
>
> When done, message the `ansible-devils-advocate` directly with your system security findings. Also message the team lead with your status: APPROVED, NEEDS REVISION, or BLOCKED.

**`ansible-devils-advocate`** with spawn prompt:
> Review the implementation spec at `[spec file path]` for completeness, feasibility, and potential issues.
>
> Evaluate:
> - Are the goals clear and achievable?
> - Is the scope well-defined? Any missing hosts/groups/services?
> - Are there gaps in the proposed changes?
> - Are the alternatives reasonable? Is there a better approach not considered?
> - Are the dependencies complete?
> - Is the testing plan sufficient?
> - Is the rollback plan realistic?
> - Any risks not identified?
>
> **Important**: The security auditors will message you directly with their findings. Incorporate their security perspective into your overall assessment before finalizing your review.
>
> When done, message the team lead with your status: APPROVED, NEEDS REVISION, or BLOCKED.

### Step 3.3: Iterate

- If all three say **APPROVED**: shut down the review team and proceed to finalization.
- If any say **NEEDS REVISION**: update the spec based on their feedback, show the user what changed, and message the reviewer(s) that requested changes to re-review the updated spec.
- Max **3 rounds**. If not resolved, present the outstanding concerns to the user for a decision.

### Step 3.4: Clean up the review team

Finish the reviewers using the harness's supported lifecycle controls after collecting their findings. Release temporary task resources.

---

## Phase 4: Finalize

1. Update the spec's **Status** field to `Reviewed`.
2. Save the final version to the repository-relative `specs/` directory.
3. Present a summary to the user:
   - Spec location
   - Key decisions made during the dialog
   - Any outstanding concerns from reviewers that were noted but not addressed
4. Ask the user: **"Would you like to run `/ansible-implementation` now with this spec?"**
   - If yes: invoke the `/ansible-implementation` skill with a reference to the spec file path and a summary of the goals.
   - If no: end the session.
