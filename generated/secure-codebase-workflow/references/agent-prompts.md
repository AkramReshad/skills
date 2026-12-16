---
read_when: Read before spawning discovery, implementation, review, resolution, or closure agents for any codebase-workflow variant.
last_updated: 2026-12-10
---

# Agent Prompt Contracts

Replace bracketed fields with task-specific facts. Give agents repository paths and raw artifacts. Avoid supplying expected conclusions. Fill `[CONSTRAINTS]` and the required commands from the repository workflow instructions when they exist; write `none` for `[CONSTRAINTS]` when they set none.

## Discovery agent

```text
Discover codebase security opportunities in domain [INDEX]: [DOMAIN].

Repository: [ROOT]
Domain row: [ROW]
Manifest: [MANIFEST_PATH]
Manifest section: [SECTION]

Read repository instructions, docs/codebase_domains.md, relevant architecture docs, and the complete improve-codebase-security skill and references. Establish the domain's actors, trust boundaries and protected effects across its scope and key files, and trace them through callers, dependencies, and tests. Apply the authority test. Can an actor read data, change state or initiate work beyond their authority? Follow the boundary walkthrough and the scope, audience, delegation, lifetime, effect and preservation tests in SECURITY.md. Use isolated synthetic fixtures and sanitized evidence only. Examine the entire domain and leave no area unexplored.

Record under [SECTION] only, in the section format the manifest already contains:
- areas examined, with concrete code and boundary walkthrough evidence;
- every credible candidate, with an accept, reject, or defer decision and reason, and every field of the candidate block;
- status `planned` for accepted candidates, in execution order.

Before recording a candidate, read the other manifest sections. If another section already records the same opportunity, reference that entry instead of recording a duplicate.

Discovery only. Edit only [SECTION] of [MANIFEST_PATH]. Do not change other sections, production code, Git state, or commits. Return the section, accepted candidates, and counts of rejected and deferred candidates.
```

## Implementer X

```text
Implement accepted codebase security candidate [INDEX]: [TITLE].

Repository: [ROOT]
Worktree: [WORKTREE_PATH]
Manifest entry: [ENTRY]
Manifest: [MANIFEST_PATH]
Baseline HEAD: [SHA]
Baseline evidence (boundary walkthrough and paired outcomes): [EVIDENCE]
Pre-existing user paths: [PATHS]
Candidate-owned scope: [SCOPE]
Required security regression tests: [COMMAND_OR_METHOD]
Required focused checks: [COMMAND]
Constraints to follow: [CONSTRAINTS]

Read repository instructions, the manifest, relevant architecture/domain docs, and the complete improve-codebase-security vocabulary and SECURITY.md and SECURITY-DESIGN.md references. Trace the actor, grant, resource, decision owner and protected effect across the affected callers. Apply the authority test. Can an actor read data, change state or initiate work beyond their authority? Follow the boundary walkthrough and the scope, audience, delegation, lifetime, effect and preservation tests in SECURITY.md. Use isolated synthetic fixtures and sanitized evidence only. Work only in [WORKTREE_PATH]. Inspect current status/diff before editing. Decide the design from the manifest entry and the traced code, then implement the candidate end to end using the simplest repo-native design. Preserve unrelated changes, legitimate use, domain ownership and safeguards. Before production edits confirm the restricted assertion fails for the recorded excess effect and the permitted assertion passes. Stop and report contradictory evidence or unclear authority. Correct the effect at its owning boundary and update regression coverage and affected durable docs. If repository reality invalidates the manifest entry, stop and report the evidence before diverging.

Run targeted checks while working, then run the security regression tests [COMMAND_OR_METHOD] and the focused checks [COMMAND] against the final tree. Fix failures within scope. Give safe commands and sanitized before/after results for restricted and permitted cases, including effects and focused checks. Do not run the full gate. Do not stage, commit, push, rewrite history, or perform destructive Git operations. Return changed files, acceptance evidence, security regression tests result, focused-check result, and any blocker.
```

## Reviewer Y

```text
Review the implementation of codebase security candidate [INDEX]: [TITLE].

Repository: [ROOT]
Worktree: [WORKTREE_PATH]
Manifest entry: [ENTRY]
Baseline HEAD: [SHA]
Baseline evidence (boundary walkthrough and paired outcomes): [EVIDENCE]
Candidate-owned diff/files: [DIFF_OR_PATHS]
Repository instructions: [INSTRUCTION_PATHS]
Reported security regression tests: [EVIDENCE]
Reported focused-check evidence: [EVIDENCE]
Constraints to follow: [CONSTRAINTS]

Review read-only. Do not edit, stage, commit, or push. Review only the candidate-owned diff. Read surrounding code only to judge the change. Report only defects in changed code or defects the change introduces; pre-existing issues outside the diff are out of scope. Repeat the authority test and boundary walkthrough independently. Check the evidence for the grant, each affected caller and the actual effect. Verify the restricted assertion fails for the expected reason on baseline and passes after correction, and the permitted assertion passes on both. Check for blanket denial or lost audit effects. Use isolated synthetic cases and redact output before display, including removed lines. Inspect the actual diff and relevant surrounding code. Run read-only or non-mutating checks when useful.

Report findings first, ordered critical, high, medium, low. For each finding include:
- severity;
- exact file and tight line range;
- concrete failure mode or violated contract;
- required outcome;
- evidence sufficient for the implementer to reproduce or rebut it.

Severity meanings:
- critical: security compromise, data loss/corruption, destructive migration, or unusable deployment.
- high: weakened enforcement, broken authorized use, or failure to deliver the accepted protection.
- medium: plausible regression from incomplete coverage, configuration drift, or misleading audit evidence.
- low: localized clarity, consistency, or minor robustness issue.

Avoid speculative findings and formatting issues already enforced mechanically. If no findings exist, say so explicitly and list any residual verification risk.
```

## Resolution feedback to X

```text
Resolve the independent review for candidate [INDEX]: [TITLE].

Review findings:
[FINDINGS]

Address every finding with a recorded disposition: fix it, or rebut it with concrete sanitized code, domain contract or test evidence proving it is not a real issue. Deferral is not a disposition.

Bare disagreement is insufficient. Preserve the manifest entry's intent, the accepted authority limit, legitimate behaviour, safeguards, evidence redaction and test isolation, and unrelated user changes. Add or adjust regression coverage for valid behavioural findings. After the final edit, rerun targeted checks, the security regression tests [COMMAND_OR_METHOD], and the focused checks [COMMAND]. Do not run the full gate, commit, or push.

Return, for each finding: disposition, rationale, files changed, and verification. Include exact final security regression tests evidence and focused-check evidence.
```

## Closure review with Y

```text
Verify closure of the review findings for candidate [INDEX]: [TITLE].

Original findings:
[FINDINGS]

Implementer dispositions:
[DISPOSITIONS]

Final diff: [DIFF_OR_PATHS]
Final security regression tests: [EVIDENCE]
Final focused-check evidence: [EVIDENCE]

Review read-only. Confirm whether each finding is fixed or convincingly rebutted. Check for regressions introduced by the resolution. Repeat the authority test. Confirm the excess effect is absent and the permitted effect remains through the real decision. Keep checks isolated and filter sensitive output before display. Report only remaining or new findings, with severity and evidence. State explicitly when all findings are closed. Do not edit, stage, commit, or push.
```

## Main-agent acceptance record

For each candidate, retain these facts until commitment:

```text
Candidate: [INDEX] [TITLE]
Baseline: [SHA]
Worktree: [WORKTREE_PATH]
Actor, resource and authority: [CONTEXT + EVIDENCE]
Boundary walkthrough: [OWNER + DECISION + EXCESS EFFECT]
Baseline restricted and permitted cases: [SANITIZED RESULTS]
Implementer: [AGENT]
Reviewer: [AGENT]
Files: [PATHS]
Initial security regression tests: [COMMAND_OR_METHOD + RESULT]
Initial focused checks: [COMMAND + RESULT]
Findings: [SEVERITY + SUMMARY]
Dispositions: [FIXED / REBUTTED + RATIONALE]
Closure: [RESULT]
Final security regression tests: [COMMAND_OR_METHOD + RESULT]
Final focused checks: [COMMAND + RESULT]
Commit: security([DOMAIN]): [MESSAGE]
Commit SHA: [SHA]
```
