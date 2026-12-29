---
name: repair-codebase-workflow
description: "Orchestrate codebase repairs end to end: run improve-codebase-quality across every domain, write an ordered issue manifest, then implement each nonempty domain/severity group in its own parallel worktree through a fresh implementer, focused checks, independent review, finding resolution, closure review, and a scoped repair(domain) commit. Use only when explicitly invoked as $repair-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Repair Codebase Workflow

Run the workflow as the main agent. Retain quality decisions, sequencing, review adjudication, gate acceptance, staging, and commits. Delegate bounded exploration, implementation, and review tasks.

Invocation authorizes the subagents required by this workflow. Respect repository instructions and user scope throughout.

## Precedence

When instructions conflict, the higher source wins:

1. The user's prompt when invoking the workflow. It overrides everything below.
2. The repository workflow instructions in `.codebase_workflows/repair/instructions.md`, when the file exists.
3. This workflow and the skills it uses.

## Required skills and references

1. Use `improve-codebase-quality` for complete domain review, vocabulary, issue validation, accepted non-issues, and fix guidance.
2. Before spawning any workflow subagent, read [references/agent-prompts.md](references/agent-prompts.md) completely and use its contracts.
3. If `improve-codebase-quality` is unavailable, stop and report the missing dependency.

## Invariants

- Give the main agent full initiative within the user's authorized repository and workflow.
- Preserve user and pre-existing changes. Never include unrelated work in a repair commit.
- Assign agents per nonempty domain/severity group, such as `ingestion/critical` or `ingestion/high`. Each assignment covers every source issue in that group. Never spawn an agent per source issue.
- Process all validated source issues regardless of severity.
- Keep persistent review artifacts uncommitted. Do not delete accepted non-issues.
- Keep the manifest in `.codebase_workflows/repair/`. Never stage or commit it.
- Run groups in parallel, each in its own Git worktree under `.codebase_workflows/repair/worktrees/`, created from its baseline. Advance each group independently as its agents return. Integrate commits onto the workflow branch one at a time.
- Remove each group's worktree and branch once its commit is integrated.
- Use a fresh implementer agent and a fresh reviewer agent for every group. Spawn both as non-forked subagents on the main agent's model with effort `medium` or the closest equivalent.
- Reuse the original implementer agent for review resolution.
- Do not let implementation or reviewer agents commit, push, or modify Git history.
- Require focused checks after implementation and again after review-driven changes.
- Run the repository's full gate once, after every group is integrated onto the workflow branch. Before then, run only focused checks: type checking, linting, and focused tests.
- Do not commit with failed focused checks or unresolved findings.
- Commit only the group's changes using `repair(<domain>): <succinct message>`.

## Phase 0: Establish control

1. Read repository instructions, starting docs, architecture/domain language, conventions, notes, and relevant runbooks.
2. Read `.codebase_workflows/repair/instructions.md` when it exists. Only the main agent reads it; never give the file or its path to a subagent. Take from it the tools, commands, and limits this repository requires: verification and focused-check commands, the full gate, how many groups or agents run at once, and constraints on what agents may run. The workflow never creates or edits this file.
3. Inspect `git status`, current branch, HEAD, and recent commits.
4. Record pre-existing modified, deleted, and untracked paths. Treat them as user-owned unless the workflow creates them.
5. Determine the repository's full gate from its instructions. Prefer the declared aggregate command. If none exists, compose formatting, linting, type checking, tests, and builds appropriate to the repository. Determine the focused checks: type checking, linting, and the tests covering changed code.
6. Use `.codebase_workflows/repair/manifest.md` in the workflow checkout as the manifest path. Create the folder when it is absent.
7. Record the current branch as the workflow branch and its HEAD as the workflow base. Group commits integrate onto the workflow branch.

## Phase 1: Discover and validate all issues

1. Apply `improve-codebase-quality` as the main agent, coordinating its domain reviewers and separate validation agents. Complete both passes for every domain before implementation.
2. Retain every validated issue, including existing valid issues. Do not limit findings or select one or two candidates. Reconcile duplicates and accepted non-issues personally.
3. Write the issue manifest at the manifest path from [references/manifest-template.md](references/manifest-template.md). Overwrite an existing manifest. Record every validated issue, ordered by severity and implementation dependencies, with every field of the template's issue block.
4. Use `planned`, `implementing`, `reviewing`, `resolving`, and `complete` as manifest statuses.
5. If the user requested proposal review before execution, pause after the manifest. Otherwise continue through all validated issues. Respect any explicitly scoped exclusions.
6. Keep `.codebase_workflows/code_review/` uncommitted, including issue files and `non-issues.md`. The discovery skill's prohibition on implementation and commits applies to discovery; the following phases authorize implementation and scoped commits.

## Phase 2: Form domain/severity groups

1. Partition all validated issues by domain into three severity groups: `critical`, `high`, and `remaining`, which holds the Medium, Low, NIT, and Tests sections. Create no empty groups. Do not create separate assignments for individual issues within a group.
2. Review every group personally. Reconcile overlaps, sequencing dependencies, naming, and incompatible ownership before implementation.
3. Update the manifest with each issue's group and the final group order.

## Phase 3: Execute groups in parallel

Start domain/severity groups in manifest order. For each group, complete 3A and spawn its implementer in 3B, then start the next group's 3A without waiting. When an agent returns, continue that group's cycle from where it stopped. Groups advance independently; commits integrate one at a time in 3F. Each group's implementer and reviewer each handle the entire group; do not spawn separate agents for individual source issues.

### 3A. Baseline

1. Record the current HEAD as the group baseline.
2. Create the group's worktree under `.codebase_workflows/repair/worktrees/` and its branch from the baseline. Run all implementation, verification, focused-check, and commit work for this group in that worktree.
3. Identify the files owned by this group and note overlap with other in-flight groups.
4. Revalidate every source issue in the group against the current tree. If a preceding repair resolved an issue, verify that outcome, record it as resolved, and remove its local issue entry. Continue with all remaining issues in the same group. If every issue is already resolved, remove the group's worktree and branch and end the group without creating an empty commit.
5. Mark the group `implementing` in the manifest.

### 3B. Implement

1. Spawn a fresh non-forked implementer agent `X` on the main agent's model with effort `medium` or the closest equivalent, using the implementer prompt contract. Give it the group's worktree path.
2. Require `X` to implement the group end to end, update affected durable docs, add regression coverage where appropriate, run the issue-specific verification, and run focused checks.
3. Require exact issue-specific verification and focused-check commands and key output. A reported pass without command evidence is insufficient.
4. Require `X` to stop without committing.
5. When `X` returns, inspect the resulting diff, status, and focused-check evidence personally. Return out-of-scope changes to `X` for correction without discarding user work.

### 3C. Review

1. Mark the group `reviewing`.
2. Spawn a fresh non-forked reviewer agent `Y` on the main agent's model with effort `medium` or the closest equivalent, using the reviewer prompt contract.
3. Give `Y` the group's worktree path, the group's manifest entries, baseline HEAD, current group-owned diff, repository instructions, and focused-check evidence.
4. Require a read-only, findings-first review. `Y` must not edit files.
5. Scope `Y` to the group-owned diff. `Y` reads surrounding code only to judge the change and reports only defects in changed code or defects the change introduces. Pre-existing issues outside the diff are out of scope.
6. Require every finding to include severity, exact location, failure mode, and required outcome.

Severity meanings:

- `critical`: security compromise, data loss/corruption, destructive migration, or unusable deployment.
- `high`: functional defect, likely regression, broken contract, race, or unresolved source issue.
- `medium`: maintainability, performance, observability, or test weakness with plausible impact.
- `low`: localized clarity, consistency, or minor robustness issue.

### 3D. Resolve findings with X

1. Mark the group `resolving`.
2. Send the complete review back to the original implementer `X` with the resolution prompt contract.
3. Require a disposition for every finding.
4. Every finding must be fixed or rebutted. `X` may rebut a finding only with concrete code evidence proving it is a false positive. Deferral is not a disposition.
5. Require `X` to update code/tests/docs as appropriate and rerun the issue-specific verification and focused checks after its final change.
6. The main agent adjudicates disputes. Never accept a bare disagreement.

### 3E. Close review

1. If the review contained findings, send the final diff and dispositions back to reviewer `Y` using the closure prompt.
2. Repeat resolution and closure while any finding remains valid or a new finding appears.
3. Inspect final status and diff personally.
4. Confirm final issue-specific verification and focused-check evidence reflect the post-review tree. Run the focused checks as main agent when evidence is incomplete or the tree changed afterward.

### 3F. Commit

1. Derive a concise stable domain slug from the manifest, such as `ingestion-control`, `backfill`, `market-data`, `data-sources`, or `chart-persistence`.
2. Verify every source issue in the group is resolved, remove its entry from the local domain issue file, and mark the group `complete` in the manifest. Keep unresolved findings and accepted non-issues intact.
3. In the group's worktree, stage only implementation files and affected durable docs. Do not stage the manifest or `.codebase_workflows/code_review/` artifacts.
4. Review the staged diff.
5. Commit with `repair(<domain>): <succinct message>`.
6. Rebase the group's commit onto the current workflow branch. Resolve conflicts while preserving newer changes. If the rebase changed the base, rerun the issue-specific verification and focused checks in the worktree.
7. Fast-forward the workflow branch to the rebased commit. Integrate one group at a time.
8. Verify the commit and clean separation from pre-existing user changes.
9. Record the commit SHA in the main-agent acceptance record. Do not create a manifest-only change solely to record the SHA.
10. Remove the group's worktree and delete its branch.

## Phase 4: Final gate

After every group is integrated onto the workflow branch and its worktree removed, run the repository's full gate on the workflow branch as main agent. Record the exact command and key output.

If the full gate fails, spawn one non-forked subagent on the main agent's model with effort `medium` or the closest equivalent to fix it. That subagent keeps working until the full gate passes.

## Failure and revision handling

- If a manifest entry is materially wrong, pause the current implementation, revise it as main agent, and restart the group's cycle with a fresh implementer. Do not silently diverge.
- If focused checks or the final full gate expose a pre-existing failure, prove it against the recorded baseline. The workflow still requires a green final full gate unless the user explicitly changes acceptance.
- If user changes overlap the group, preserve them and ask only when intent cannot be recovered safely.
- If an agent becomes unavailable, spawn a replacement with the group's manifest entries, baseline, current diff, and recorded findings. Preserve the group's cycle and worktree.
- If a destructive action or external authority is required, stop for approval.

## Completion

Finish only when every validated issue has a committed repair or evidence that an earlier repair resolved it, and:

- every review finding is fixed or rebutted and closed;
- every group's final tree passed its focused checks before commit;
- the workflow branch passed the full gate after every group was integrated;
- commits are scoped and integrated onto the workflow branch;
- no workflow-created worktrees or branches remain;
- issue-specific verification proves each repaired issue is resolved;
- durable docs reflect implemented behaviour where affected;
- local issue files reflect remaining findings and accepted non-issues;
- `.codebase_workflows/code_review/` artifacts are absent from commits;
- the manifest is absent from commits;
- pre-existing user changes remain intact.

After all completion conditions are satisfied:

1. Squash every workflow commit since the workflow base into one commit on the workflow branch, using `repair: <succinct summary>` with one body line per squashed commit subject. Include no pre-existing user changes.
2. Confirm the squashed commit's tree is identical to the tree that passed the full gate.
3. Push the completed branch.
4. Reply with this Markdown structure and nothing else: a bold header line, a blank line, and a bulleted list with one item per field. When the workflow spans multiple repositories, repeat the `- Commit:` bullet once per pushed repository. The `Notable findings` bullet is optional: include it only when the run found something worth knowing that the other bullets do not show, and omit it otherwise.

   **repair workflow complete.**

   - Commit: <sha> <subject>, pushed to <branch>
   - Domains examined: <n>
   - Issues: <n> repaired, <n> already resolved
   - Review findings: <n> fixed, <n> rebutted
   - Full gate: <command> passed
   - Notable findings: <up to three short sentences>
