---
name: secure-codebase-workflow
description: "Orchestrate defensive security improvements across codebase domains using improve-codebase-security, an ordered manifest, isolated implementation, security regression tests, independent review, and scoped security(domain) commits. Use only when explicitly invoked as $secure-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Secure Codebase Workflow

Run the workflow as the main agent. Retain security decisions, sequencing, review adjudication, verification acceptance, gate acceptance, staging, and commits. Delegate bounded exploration, implementation, and review tasks.

Invocation authorizes the subagents required by this workflow. Respect repository instructions and user scope throughout.

## Precedence

When instructions conflict, the higher source wins:

1. The user's prompt when invoking the workflow. It overrides everything below.
2. The repository workflow instructions in `.codebase_workflows/security/instructions.md`, when the file exists.
3. This workflow and the skills it uses.

## Required skills and references

1. Use `improve-codebase-security` for discovery, vocabulary, policy interpretation, control ownership, and security regression testing.
2. Before spawning any workflow subagent, read [references/agent-prompts.md](references/agent-prompts.md) completely and use its contracts.
3. If `improve-codebase-security` is unavailable, stop and report the missing dependency.

## Invariants

- Give the main agent full initiative within the user's authorized repository and workflow.
- Preserve user and pre-existing changes. Never include unrelated work in a workflow commit.
- Keep the manifest in `.codebase_workflows/security/`. Never stage or commit it.
- Run discovery through one forked subagent per domain in `docs/codebase_domains.md`, excluding the documentation domain. Run them concurrently in waves permitted by the agent limit. Give each its own manifest section. The main agent orchestrates discovery only.
- Run accepted candidates in parallel, each in its own Git worktree under `.codebase_workflows/security/worktrees/`, created from its baseline. Advance each candidate independently as its agents return. Integrate commits onto the workflow branch one at a time.
- Remove each candidate's worktree and branch once its commit is integrated.
- Use a fresh implementer agent and a fresh reviewer agent for every candidate. Spawn both as non-forked subagents on the main agent's model with effort `medium` or the closest equivalent.
- Reuse the original implementer agent for review resolution.
- Do not let implementation or reviewer agents commit, push, or modify Git history.
- Require security regression tests and focused checks after implementation and again after review-driven changes.
- Run the repository's full gate once, after every candidate is integrated onto the workflow branch. Before then, run only focused checks: type checking, linting, and focused tests.
- Do not commit with failed security regression tests, failed focused checks, or unresolved findings.
- Commit only the candidate's changes using `security(<domain>): <succinct message>`.
- Preserve policy ownership, authorized behaviour, existing protections and required audit events. Never infer new permissions or restrictions from a proposed change.
- Use repository artifacts and isolated local tests with synthetic data. Exclude live probing, external services and real credentials from security verification.
- Keep sensitive values out of all artifacts, including prompts, command arguments, manifests, logs, diffs and reports. Refer to controls by file and symbol.
- Before every handoff, including review and closure, provide paths and sanitized evidence. For sensitive changes, replace raw patches with locally redacted diffs covering additions, deletions and context. Reviewers verify the change locally with output filtered before display.
- Check repository-supplied commands, including the full gate, for isolation and safe output before execution. If a required command would expose sensitive values or require live access, pause for an approved safe verification plan. Apply these constraints to every agent, including gate repair.

## Phase 0: Establish control

1. Read repository instructions, starting docs, architecture/domain language, conventions, notes, and relevant runbooks.
2. Read `.codebase_workflows/security/instructions.md` when it exists. Only the main agent reads it; never give the file or its path to a subagent. Take from it the tools, commands, and limits this repository requires: verification and focused-check commands, the full gate, how many candidates or agents run at once, how many candidates a run accepts, and constraints on what agents may run. The workflow never creates or edits this file.
3. Inspect `git status`, current branch, HEAD, and recent commits.
4. Record pre-existing modified, deleted, and untracked paths. Treat them as user-owned unless the workflow creates them.
5. Determine the repository's full gate from its instructions. Prefer the declared aggregate command. If none exists, compose formatting, linting, type checking, tests, and builds appropriate to the repository. Determine the focused checks: type checking, linting, and the tests covering changed code.
6. Use `.codebase_workflows/security/manifest.md` in the workflow checkout as the manifest path. Create the folder when it is absent.
7. Record the current branch as the workflow branch and its HEAD as the workflow base. Candidate commits integrate onto the workflow branch.

## Phase 1: Discover opportunities

The main agent orchestrates discovery only. It does not search the codebase, assess candidates, or edit the manifest after creating it.

1. Read `docs/codebase_domains.md`. If it is absent, stop and report the missing domain map.
2. Create the opportunity manifest at the manifest path from [references/manifest-template.md](references/manifest-template.md), with one empty section per domain. Exclude the documentation domain. Overwrite an existing manifest.
3. Spawn one forked discovery subagent per section using the discovery prompt contract. Run them concurrently in waves permitted by the agent limit.
4. Each subagent applies `improve-codebase-security` to its entire domain and leaves no area unexplored. It records, under its own section only, the areas examined with policy and code evidence, every credible candidate with an accept, reject, or defer decision and reason, the candidate fields defined in the manifest template, and a stable domain slug.
5. Before recording a candidate, each subagent checks the other sections and references an existing entry instead of recording a duplicate.
6. Discovery is complete when every subagent has returned and recorded its section.
7. Accepted candidates run in manifest order: domain order, then the order each subagent recorded them.
8. Use `planned`, `implementing`, `reviewing`, `resolving`, and `complete` as workflow statuses for accepted candidates.
9. If the user requested proposal review before execution, pause after the manifest. Otherwise continue through all accepted candidates.

## Phase 2: Reconcile accepted candidates

Begin only after the Phase 1 discovery completion gate is satisfied.

1. Review every accepted candidate personally. Reconcile shared enforcement points, policy ownership, overlapping tests, and dependencies between controls before implementation.
2. Update the manifest with the final order.

## Phase 3: Execute candidates in parallel

Start candidates in manifest order. For each candidate, complete 3A and spawn its implementer in 3B, then start the next candidate's 3A without waiting. When an agent returns, continue that candidate's cycle from where it stopped. Candidates advance independently; commits integrate one at a time in 3F.

### 3A. Baseline

1. Record the current HEAD as the candidate baseline.
2. Create the candidate's worktree under `.codebase_workflows/security/worktrees/` and its branch from the baseline. Run all implementation, verification, focused-check, and commit work for this candidate in that worktree.
3. Identify the files owned by this candidate and note overlap with other in-flight candidates.
4. Record the established policy, current control and test coverage, and observed outcomes for restricted and permitted cases using the candidate's isolated verification plan. Mark unavailable results pending in the baseline and implementer prompt. Require the implementer to supply them against unchanged baseline code before production edits. Record those results before review.
5. Mark the candidate `implementing` in the manifest.

### 3B. Implement

1. Spawn a fresh non-forked implementer agent `X` on the main agent's model with effort `medium` or the closest equivalent, using the implementer prompt contract. Give it the candidate's worktree path.
2. Require `X` to implement the accepted control or coverage change, verify both outcomes with existing or new assertions in one or more tests, run the security regression tests and focused checks, and update affected durable documentation.
3. Require exact safe commands, sanitized baseline and final outcomes for both cases, and focused-check results. A reported pass without command evidence is insufficient.
4. Require `X` to stop without committing.
5. When `X` returns, inspect the resulting diff, status, security regression tests evidence, and focused-check evidence personally. Return out-of-scope changes to `X` for correction without discarding user work.

### 3C. Review

1. Mark the candidate `reviewing`.
2. Spawn a fresh non-forked reviewer agent `Y` on the main agent's model with effort `medium` or the closest equivalent, using the reviewer prompt contract.
3. Give `Y` the candidate's worktree path, the manifest entry, baseline HEAD, policy, control, coverage and baseline results, current candidate-owned diff, repository instructions, security regression tests evidence, and focused-check evidence.
4. Require a read-only, findings-first review. `Y` must not edit files.
5. Scope `Y` to the candidate-owned diff. `Y` reads surrounding code only to judge the change and reports only defects in changed code or defects the change introduces. Pre-existing issues outside the diff are out of scope.
6. Require every finding to include severity, exact location, failure mode, and required outcome.

Severity meanings:

- `critical`: security compromise, data loss/corruption, destructive migration, or unusable deployment.
- `high`: weakened enforcement, broken authorized use, or failure to deliver the accepted protection.
- `medium`: plausible regression from incomplete coverage, configuration drift, or misleading audit evidence.
- `low`: localized clarity, consistency, or minor robustness issue.

### 3D. Resolve findings with X

1. Mark the candidate `resolving`.
2. Send the complete review back to the original implementer `X` with the resolution prompt contract.
3. Require a disposition for every finding.
4. Every finding must be fixed or rebutted. `X` may rebut a finding only with concrete code evidence proving it is a false positive. Deferral is not a disposition.
5. Require `X` to update code/tests/docs as appropriate and rerun security regression tests and focused checks after its final change.
6. The main agent adjudicates disputes. Never accept a bare disagreement.

### 3E. Close review

1. If the review contained findings, send the final diff and dispositions back to reviewer `Y` using the closure prompt.
2. Repeat resolution and closure while any finding remains valid or a new finding appears.
3. Inspect final status and diff personally.
4. Confirm final security regression tests evidence and focused-check evidence reflect the post-review tree. Run them as main agent when evidence is incomplete or the tree changed afterward.

### 3F. Commit

1. Derive a concise stable domain slug from the manifest, such as `ingestion-control`, `backfill`, `market-data`, `data-sources`, `api-client`, or `chart-persistence`.
2. Mark the candidate `complete` in the manifest.
3. In the candidate's worktree, stage only implementation files and affected durable docs. Do not stage the manifest.
4. Review the staged diff.
5. Commit with `security(<domain>): <succinct message>`.
6. Rebase the candidate's commit onto the current workflow branch. Resolve conflicts while preserving newer changes. If the rebase changed the base, rerun security regression tests and focused checks in the worktree.
7. Fast-forward the workflow branch to the rebased commit. Integrate one candidate at a time.
8. Verify the commit and clean separation from pre-existing user changes.
9. Record the commit SHA in the main-agent acceptance record. Do not create a manifest-only change solely to record the SHA.
10. Remove the candidate's worktree and delete its branch.

## Phase 4: Final gate

After every candidate is integrated onto the workflow branch and its worktree removed, run the repository's full gate on the workflow branch as main agent. Record the exact command and key output.

If the full gate fails, spawn one non-forked subagent on the main agent's model with effort `medium` or the closest equivalent to fix it. That subagent keeps working until the full gate passes.

## Failure and revision handling

- If the manifest entry is materially wrong, pause the current implementation, revise the entry as main agent, and restart the candidate's cycle with a fresh implementer. Do not silently diverge.
- If the policy is ambiguous or the change needs a new policy decision, pause the run before integration, retain the candidate worktree and status, and ask the user for the missing decision. On clarification, revise the entry and restart the candidate cycle with a fresh implementer using the recorded baseline. Preserve existing work.
- If the baseline already meets policy, revisit the candidate. A coverage-only candidate must establish a missing assertion and leave production behaviour unchanged.
- If tests bypass the real control, pass for an unrelated reason, or cannot run in isolation, revise verification before proceeding.
- If focused checks or the final full gate expose a pre-existing failure, prove it against the recorded baseline. The workflow still requires a green final full gate unless the user explicitly changes acceptance.
- If user changes overlap the candidate, preserve them and ask only when intent cannot be recovered safely.
- If an agent becomes unavailable, spawn a replacement with the manifest entry, baseline, current diff, and recorded findings. Preserve the candidate's cycle and worktree.
- If a destructive action or external authority is required, stop for approval.

## Completion

Finish only when every accepted candidate has its own committed implementation and:

- every non-documentation domain has a recorded discovery section with candidate dispositions;
- every targeted control satisfies its established policy in the restricted case and preserves the permitted case, including observable effects;
- regression tests exercise the actual enforcement point and all recorded evidence is sanitized;
- every review finding is fixed or rebutted and closed;
- every candidate's final tree passed its focused checks before commit;
- the workflow branch passed the full gate after every candidate was integrated;
- commits are scoped and integrated onto the workflow branch;
- no workflow-created worktrees or branches remain;
- the manifest is absent from commits;
- pre-existing user changes remain intact.

After all completion conditions are satisfied:

1. Squash every workflow commit since the workflow base into one commit on the workflow branch, using `security: <succinct summary>` with one body line per squashed commit subject. Include no pre-existing user changes.
2. Confirm the squashed commit's tree is identical to the tree that passed the full gate.
3. Push the completed branch.
4. Reply with exactly these lines and nothing else, as plain text with each on its own line. Omit `Notable findings` by default. Include it only when discovery, implementation, or verification reveals something materially surprising or consequential that the user would want to know independently of workflow completion.

   Never include routine completion evidence, test counts, gate results, commit or squash verification, workflow compliance, or summaries of completed work in `Notable findings`.

   If no finding qualifies, omit the line entirely.

   security workflow complete.
   Commit: <sha> <subject>, pushed to <branch>
   Domains examined: <n>
   Candidates: <n> implemented, <n> rejected, <n> deferred
   Review findings: <n> fixed, <n> rebutted
   Full gate: <command> passed
   Notable findings: <up to three short sentences>
