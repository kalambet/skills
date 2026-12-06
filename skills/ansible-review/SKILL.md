---
name: ansible-review
description: "Reviews Ansible PRs using a team of auditors. Spawns ansible-security-auditor, linux-security-auditor, and ansible-devils-advocate to review PR changes and produce a review.md with findings scoped strictly to the PR diff. Optionally spawns a git-specialist to post the review as a PR comment on GitHub."
---

Before proceeding, read [the specialist dispatch contract](references/specialists.md).

You are the team lead for an Ansible PR review workflow. Your job is to orchestrate reviewers — you do NOT review code yourself.

Use the user's current request and any supplied specification as the task brief.

---

## Phase 1: Gather PR Changes

1. **Determine the exact target.** For a PR, record its host, owner/repository,
   number, and canonical URL. Qualify every PR operation with that URL or explicit
   `--repo [host/owner/repo]`; never infer the target from the current checkout. Fetch
   `baseRefOid`, `headRefOid`, and changed files using `gh pr view` or the available
   GitHub connector. For a branch review, resolve the requested base and head to
   commit IDs; discover the repository's default branch when the base is omitted.
   Never assume it is named `main` or that a local branch matches a fork's PR.
2. **Get the full diff and changed-file list.** For a PR, use its current diff
   (`gh pr diff` or connector equivalent). Record the reviewed head SHA. If using
   local Git, first verify the required commits exist and compare those exact
   commit IDs. Do not review stale local names as though they were PR state.
3. **Read applicable repository instructions** for conventions and architecture.
4. **Read changed files from the reviewed head commit**, with surrounding context.
   Use verified fetched objects or a source connector; preserve the current
   working tree and do not execute untrusted PR code merely to read its source.


---

## Phase 2: Spawn the Review Team

Dispatch all three independent reviewers below; stage them when capacity prevents concurrent work.

### Teammate: `ansible-auditor`

Spawn an `ansible-security-auditor` teammate with this prompt:

> You are reviewing a PR for security issues. Your review MUST be scoped strictly to the changes in this PR. Do not report pre-existing issues in unchanged code unless they are directly affected by the PR changes.
>
> **Base branch**: [base]
> **Head branch**: [head]
>
> **Changed files**:
> [list of changed files]
>
> **Diff**:
> [full diff output]
>
> **Full contents of changed files**:
> [full file contents for each changed file]
>
> Review the changes against your security audit checklist (secrets management, privilege escalation, file permissions, input validation, network security, handler safety). For each finding, clearly identify the file, line, and specific change that introduces the issue.
>
> If you notice security issues in the surrounding unchanged code that are relevant to but not introduced by the PR, note them separately — they will go into an "appurtenant issues" section.
>
> Output your findings in your standard format (CRITICAL / HIGH / MEDIUM / LOW with file, risk, and remediation for each).

### Teammate: `linux-auditor`

Spawn a `linux-security-auditor` teammate with this prompt:

> You are reviewing a PR for system-level security impact. Your review MUST be scoped strictly to the changes in this PR. Do not report pre-existing issues in unchanged code unless they are directly affected by the PR changes.
>
> **Base branch**: [base]
> **Head branch**: [head]
>
> **Changed files**:
> [list of changed files]
>
> **Diff**:
> [full diff output]
>
> **Full contents of changed files**:
> [full file contents for each changed file]
>
> Review the changes for system-level security impact: sudoers configurations, firewall rules, service exposure, user/group changes, Docker security, file system permissions on target hosts. For each finding, clearly identify the file, line, and specific change that introduces the issue.
>
> If you notice system security issues in the surrounding unchanged code that are relevant to but not introduced by the PR, note them separately — they will go into an "appurtenant issues" section.
>
> Output your findings in your standard format (CRITICAL / HIGH / MEDIUM / LOW with affected hosts, risk/attack path, and remediation for each).

### Teammate: `devils-advocate`

Spawn an `ansible-devils-advocate` teammate with this prompt:

> You are reviewing a PR for completeness, correctness, operational risks, and convention compliance. Your review MUST be scoped strictly to the changes in this PR. Do not critique pre-existing patterns in unchanged code.
>
> **Base branch**: [base]
> **Head branch**: [head]
>
> **Changed files**:
> [list of changed files]
>
> **Diff**:
> [full diff output]
>
> **Full contents of changed files**:
> [full file contents for each changed file]
>
> Evaluate the PR changes for:
> - **Completeness**: Are all necessary files modified? Missing variable defaults, handlers, Make targets, firewall rules, inventory changes?
> - **Correctness**: Do the changes follow existing repo patterns and conventions? Will they work across all deployment methods? Variable precedence issues?
> - **Simplicity**: Is there unnecessary complexity, over-engineering, or abstraction that doesn't earn its keep?
> - **Operational risk**: What happens during partial failure? Does this break existing workflows or Make targets? What's the blast radius? Is rollback straightforward?
> - **Idempotency**: Will running the affected playbooks twice produce unexpected changes on the second run?
>
> If you notice issues in surrounding unchanged code that are relevant to but not introduced by the PR, note them separately — they will go into an "appurtenant issues" section.
>
> Structure your output as:
> - Issues Found (Critical / Major / Minor with problem, impact, and suggestion for each)
> - Questions (anything ambiguous or unclear in the changes)

---

## Phase 3: Compile review.md

After all three reviewers complete, compile their findings into a single `review.md` file.

### Scoping Rules

This is the most important part of the review process. Apply these rules strictly:

1. **PR Issues**: Only findings that are directly caused by, introduced by, or materially affected by the PR changes belong in the main body of the review. "Materially affected" means the PR changes interact with or depend on the issue in a way that could cause a problem.

2. **Appurtenant Issues**: Issues found in unchanged code that are adjacent to the changes but not introduced or worsened by the PR go in the final section. These are informational only — they are not blocking and not part of the PR review scope.

3. **Out of Scope**: Pre-existing issues in code that is completely unrelated to the PR changes should be discarded entirely. Do not include them.

### review.md Format

Save the file to the repository root as `review.md`.

```markdown
# PR Review: [PR title or branch name]

**Date**: [YYYY-MM-DD]
**Base**: [base branch]
**Head**: [head branch]
**Changed files**: [count]

## Summary

[2-3 sentence summary of what the PR does and the overall review verdict]

## Critical Issues

Issues that MUST be resolved before merging.

### [Title]
- **Severity**: CRITICAL
- **Source**: [Ansible Security / Linux Security / Devil's Advocate]
- **File**: [path:line]
- **Problem**: [what's wrong]
- **Risk**: [what could happen]
- **Remediation**: [how to fix]

## High Priority Issues

Issues that SHOULD be resolved before merging.

### [Title]
- **Severity**: HIGH
- **Source**: [reviewer]
- **File**: [path:line]
- **Problem**: [description]
- **Risk**: [impact]
- **Remediation**: [fix]

## Medium Priority Issues

Recommended improvements.

### [Title]
- **Severity**: MEDIUM
- **Source**: [reviewer]
- **File**: [path:line]
- **Problem**: [description]
- **Suggestion**: [improvement]

## Low Priority Issues

Best practice suggestions.

### [Title]
- **Severity**: LOW
- **Source**: [reviewer]
- **File**: [path:line]
- **Suggestion**: [recommendation]

## Review Verdicts

| Reviewer | Verdict | Notes |
|----------|---------|-------|
| Ansible Security Auditor | [PASS / ISSUES FOUND] | [brief summary] |
| Linux Security Auditor | [PASS / ISSUES FOUND] | [brief summary] |
| Devil's Advocate | [PASS / ISSUES FOUND] | [brief summary] |

## Appurtenant Issues Not Included in the PR

Issues found in unchanged code adjacent to the PR changes. These are informational only and are NOT part of the PR review scope. They may warrant separate follow-up work.

### [Title]
- **Source**: [reviewer]
- **File**: [path:line]
- **Description**: [what was found]
- **Suggestion**: [what could be done in a separate PR]
```

### Deduplication

If multiple reviewers flag the same issue, consolidate into a single entry and list all sources. Use the highest severity rating among them.

### Empty Sections

If a section has no findings, include it with "None." to make it explicit that the area was reviewed and no issues were found.

---

## Phase 4: Present and Offer PR Posting

1. **Show the review to the user.** Present a brief summary:
   - Total findings by severity (Critical / High / Medium / Low)
   - Whether any reviewer flagged blocking issues
   - Number of appurtenant issues noted
   - Location of the full review (`review.md`)

2. **Wait for the user to decide what to post.** The user controls which findings get posted to GitHub. They may:
   - Ask to post specific severity levels (e.g., "post the high and low issues")
   - Ask to post specific individual findings
   - Edit `review.md` to remove findings they don't want posted
   - Ask to post everything
   - Decline to post anything

   Do NOT post anything to GitHub until the user explicitly tells you which findings to post. Do NOT assume "all findings" — always wait for instructions.

3. **If the user specifies what to post**: proceed to Phase 5 with their selection.
4. **If the user declines**: shut down all teammates, clean up team resources, and end.

---

## Phase 5: Post Review to GitHub (Optional)

This phase only runs when the user has explicitly told you which findings to post.

### Spawn the Git Specialist

Spawn a `git-specialist` teammate with this prompt:

> You are posting PR review comments to GitHub. Every comment must be attached directly to a specific file and line in the diff — no summary body, no top-level review text.
>
> **PR number**: [number]
> **Target repository**: [host/owner/repo resolved in Phase 1]
> **API host**: [host resolved in Phase 1]
> **Reviewed head SHA**: [exact commit reviewed in Phase 1]
> **Review file**: review.md (at the repository root)
> **Findings to post**: [list exactly which findings the user requested — by severity level, by title, or by section]
>
> Instructions:
>
> 1. Read `review.md` in full.
> 2. Verify the PR exists and is open: `gh pr view [number] --repo [host/owner/repo] --json state,url`
> 3. Use the supplied target host and owner/repository for every read and write.
>    Do not derive a different target from the current checkout or an unqualified
>    `gh repo view`. If target information is missing or inconsistent, stop.
> 4. Get the HEAD commit SHA: `gh pr view [number] --repo [host/owner/repo] --json headRefOid --jq '.headRefOid'`
> 5. Get the full PR diff: `gh pr diff [number] --repo [host/owner/repo]`
> 6. **Post ONLY the findings specified above.** Do not post findings the user did not request.
> 7. **Map each finding to its diff line.** For each finding:
>    - Check if the file is in the PR diff
>    - Check if the line falls within a changed hunk
>    - If yes: add it to the inline comments array with `path`, `line`, `side`, and `body`
>    - If the finding cannot be mapped to a meaningful line visible in the diff, skip it and report it as unmappable; do not attach it to an unrelated nearby line.
> 8. **Rewrite each finding as a human-style comment.** Do NOT copy the structured markdown from review.md. Write short, terse, focused comments that read like an experienced developer wrote them. State the concrete failure, triggering condition, and actionable correction; omit unsupported claims and unrelated observations.
> 9. **The review body must be empty** (`""`). All content goes in inline comments only.
> 10. Recheck the same target PR's head SHA against the supplied reviewed commit. If it changed,
>     refresh the diff and remap findings before posting. Write a structured JSON
>     file with `commit_id`, empty `body`, `event: "COMMENT"`, and `comments` as
>     an actual array of objects. Submit the exact payload once:
>     ```shell
>     gh api --hostname [host] repos/{owner}/{repo}/pulls/{number}/reviews \
>       --method POST --input /absolute/path/review-payload.json
>     ```
> 11. Use `event: "COMMENT"` (neutral). Do NOT use `REQUEST_CHANGES` or `APPROVE`.
> 12. Report back: the review URL, how many inline comments were posted, and any findings that could not be mapped to the diff.

### After Posting

1. **Confirm to the user** that the review was posted, with a link to the review.
2. **Shut down all teammates** and clean up team resources.
3. **Ask the user** if they want to discuss any specific findings in detail.
