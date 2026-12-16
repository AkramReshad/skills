---
read_when: Read before spawning implementation, review, resolution, or closure agents for the repair-codebase workflow.
last_updated: 2026-12-10
---

# Agent Prompt Contracts

Replace bracketed fields with task-specific facts. Give agents repository paths and raw artifacts. Avoid supplying expected conclusions. Fill `[CONSTRAINTS]` and the verification and focused-check commands from the repository workflow instructions when they exist; write `none` for `[CONSTRAINTS]` when they set none.

## Implementer X

```text
Implement accepted codebase repair group [INDEX]: [TITLE].

Repository: [ROOT]
Worktree: [WORKTREE_PATH]
Manifest entries: [ALL_GROUP_ENTRIES]
Domain/severity group: [DOMAIN]/[SEVERITY]
Source issues: [ALL_GROUP_ISSUE_IDS]
Manifest: [MANIFEST_PATH]
Baseline HEAD: [SHA]
Pre-existing user paths: [PATHS]
Group-owned scope: [SCOPE]
Required issue-specific verification: [VERIFICATION]
Required focused checks: [COMMAND]
Constraints to follow: [CONSTRAINTS]

Read repository instructions, the manifest, relevant architecture/domain docs, and the complete improve-codebase-quality vocabulary, source issue file, fix guidance, and accepted non-issues. Trace the current implementation and tests. Validate the trigger, consequence, and root cause of every source issue in this domain/severity group. Work only in [WORKTREE_PATH]. Inspect current status/diff before editing. Decide each fix from the manifest entries and the traced code, then implement every source issue in the group end to end using the simplest repo-native design. Handle the entire group in this assignment; do not delegate individual issues to additional agents. Preserve unrelated and pre-existing changes. Update affected durable docs and regression coverage. If repository reality invalidates a manifest entry, stop and report the evidence before diverging.

Run targeted checks while working, then run [VERIFICATION] and [COMMAND] against the final tree. Fix failures within scope. Report exact commands and key output. Do not run the full gate. Do not stage, commit, push, rewrite history, or perform destructive Git operations. Return changed files, a disposition and verification for every source issue, acceptance evidence, focused-check result, and any blocker.
```

## Reviewer Y

```text
Review the implementation of codebase repair group [INDEX]: [TITLE].

Repository: [ROOT]
Worktree: [WORKTREE_PATH]
Manifest entries: [ALL_GROUP_ENTRIES]
Domain/severity group: [DOMAIN]/[SEVERITY]
Source issues: [ALL_GROUP_ISSUE_IDS]
Baseline HEAD: [SHA]
Group-owned diff/files: [DIFF_OR_PATHS]
Repository instructions: [INSTRUCTION_PATHS]
Reported issue-specific verification: [VERIFICATION_EVIDENCE]
Reported focused-check evidence: [EVIDENCE]
Constraints to follow: [CONSTRAINTS]

Review read-only. Do not edit, stage, commit, or push. Review only the group-owned diff. Read surrounding code only to judge the change. Report only defects in changed code or defects the change introduces; pre-existing issues outside the diff are out of scope. Review every source issue in this domain/severity group within this assignment; do not delegate individual issues to additional agents. Verify every source issue is resolved and the implementation matches the manifest entries, repository contracts, callers, tests, migrations, runtime behavior, and failure modes. Inspect the actual diff and relevant surrounding code. Run read-only or non-mutating checks when useful.

Report findings first, ordered critical, high, medium, low. For each finding include:
- severity;
- exact file and tight line range;
- concrete failure mode or violated contract;
- required outcome;
- evidence sufficient for the implementer to reproduce or rebut it.

Use critical for security/data-loss/destructive-deploy failures; high for correctness/regression/contract/race/acceptance failures; medium for plausible maintainability/performance/observability/test impact; low for localized quality issues. Avoid speculative findings and formatting issues already enforced mechanically. If no findings exist, say so explicitly and list any residual verification risk.
```

## Resolution feedback to X

```text
Resolve the independent review for group [INDEX]: [TITLE].

Review findings:
[FINDINGS]

Address every finding with a recorded disposition: fix it, or rebut it with concrete code/test evidence proving it is not a real issue. Deferral is not a disposition.

Bare disagreement is insufficient. Preserve the manifest entries' intent and unrelated user changes. Add or adjust regression coverage for valid behavioral findings. After the final edit, rerun targeted checks, the issue-specific verification [VERIFICATION], and the focused checks [COMMAND]. Do not run the full gate, commit, or push.

Return, for each finding: disposition, rationale, files changed, and verification. Include exact final focused-check evidence.
```

## Closure review with Y

```text
Verify closure of the review findings for group [INDEX]: [TITLE].

Original findings:
[FINDINGS]

Implementer dispositions:
[DISPOSITIONS]

Final diff: [DIFF_OR_PATHS]
Final issue-specific verification: [VERIFICATION_EVIDENCE]
Final focused-check evidence: [EVIDENCE]

Review read-only. Confirm whether each finding is fixed or convincingly rebutted. Check for regressions introduced by the resolution. Report only remaining or new findings, with severity and evidence. State explicitly when all findings are closed. Do not edit, stage, commit, or push.
```

## Main-agent acceptance record

For each group, retain these facts until commitment:

```text
Group: [INDEX] [TITLE]
Baseline: [SHA]
Worktree: [WORKTREE_PATH]
Implementer: [AGENT]
Reviewer: [AGENT]
Files: [PATHS]
Domain/severity group: [DOMAIN]/[SEVERITY]
Source issues: [ISSUE_FILES + ALL_GROUP_IDS]
Source issue outcomes: [ID + DISPOSITION + VERIFICATION FOR EACH ISSUE]
Initial issue-specific verification: [METHOD + RESULT]
Initial focused checks: [COMMAND + RESULT]
Findings: [SEVERITY + SUMMARY]
Dispositions: [FIXED / REBUTTED + RATIONALE]
Closure: [RESULT]
Final issue-specific verification: [METHOD + RESULT]
Final focused checks: [COMMAND + RESULT]
Commit: repair([DOMAIN]): [MESSAGE]
Commit SHA: [SHA]
```
