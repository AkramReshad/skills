---
read_when: Read before spawning discovery, implementation, review, resolution, or closure agents for any codebase-workflow variant.
last_updated: 2026-12-10
---

# Agent Prompt Contracts

Replace bracketed fields with task-specific facts. Replace each `<<placeholder>>` with the invoking variant's value from its `SKILL.md` or `references/variant-prompts.md`, following the substitution rules in the workflow's Variant values section. Give agents repository paths and raw artifacts. Avoid supplying expected conclusions. Fill `[CONSTRAINTS]` and the verification and focused-check commands from the repository workflow instructions when they exist; write `none` for `[CONSTRAINTS]` when they set none.

## Discovery agent

```text
Discover <<kind>> opportunities in domain [INDEX]: [DOMAIN].

Repository: [ROOT]
Domain row: [ROW]
Manifest: [MANIFEST_PATH]
Manifest section: [SECTION]

Read repository instructions, docs/codebase_domains.md, relevant architecture docs, and the complete <<discovery skill>> skill and references. Establish the domain's <<discovery subject>> across its scope and key files, and trace them through callers, dependencies, and tests. <<apply tests>> Examine the entire domain and leave no area unexplored.

Record under [SECTION] only, in the section format the manifest already contains:
- areas examined, with concrete <<discovery evidence>> evidence;
- every credible candidate, with an accept, reject, or defer decision and reason, and every field of the candidate block;
- status `planned` for accepted candidates, in execution order.

Before recording a candidate, read the other manifest sections. If another section already records the same opportunity, reference that entry instead of recording a duplicate.

Discovery only. Edit only [SECTION] of [MANIFEST_PATH]. Do not change other sections, production code, Git state, or commits. Return the section, accepted candidates, and counts of rejected and deferred candidates.
```

## Implementer X

```text
Implement accepted <<kind>> candidate [INDEX]: [TITLE].

Repository: [ROOT]
Worktree: [WORKTREE_PATH]
Manifest entry: [ENTRY]
Manifest: [MANIFEST_PATH]
Baseline HEAD: [SHA]
Baseline evidence (<<baseline evidence>>): [EVIDENCE]
Pre-existing user paths: [PATHS]
Candidate-owned scope: [SCOPE]
Required <<verification>>: [COMMAND_OR_METHOD]
Required focused checks: [COMMAND]
Constraints to follow: [CONSTRAINTS]

Read repository instructions, the manifest, relevant architecture/domain docs, and the complete <<discovery skill>> vocabulary and <<design references>> references. <<implementer trace>> <<apply tests>> Work only in [WORKTREE_PATH]. Inspect current status/diff before editing. Decide the design from the manifest entry and the traced code, then implement the candidate end to end using the simplest repo-native design. <<implementer rules>> If repository reality invalidates the manifest entry, stop and report the evidence before diverging.

Run targeted checks while working, then run the <<verification>> [COMMAND_OR_METHOD] and the focused checks [COMMAND] against the final tree. Fix failures within scope. <<implementer report>> Do not run the full gate. Do not stage, commit, push, rewrite history, or perform destructive Git operations. Return changed files, acceptance evidence, <<verification>> result, focused-check result, and any blocker.
```

## Reviewer Y

```text
Review the implementation of <<kind>> candidate [INDEX]: [TITLE].

Repository: [ROOT]
Worktree: [WORKTREE_PATH]
Manifest entry: [ENTRY]
Baseline HEAD: [SHA]
Baseline evidence (<<baseline evidence>>): [EVIDENCE]
Candidate-owned diff/files: [DIFF_OR_PATHS]
Repository instructions: [INSTRUCTION_PATHS]
Reported <<verification>>: [EVIDENCE]
Reported focused-check evidence: [EVIDENCE]
Constraints to follow: [CONSTRAINTS]

Review read-only. Do not edit, stage, commit, or push. Review only the candidate-owned diff. Read surrounding code only to judge the change. Report only defects in changed code or defects the change introduces; pre-existing issues outside the diff are out of scope. <<reviewer verification>> Inspect the actual diff and relevant surrounding code. Run read-only or non-mutating checks when useful.

Report findings first, ordered critical, high, medium, low. For each finding include:
- severity;
- exact file and tight line range;
- concrete failure mode or violated contract;
- required outcome;
- evidence sufficient for the implementer to reproduce or rebut it.

Severity meanings:
- critical: security compromise, data loss/corruption, destructive migration, or unusable deployment.
- high: <<severity high>>
- medium: <<severity medium>>
- low: localized clarity, consistency, or minor robustness issue.

Avoid speculative findings and formatting issues already enforced mechanically. If no findings exist, say so explicitly and list any residual verification risk.
```

## Resolution feedback to X

```text
Resolve the independent review for candidate [INDEX]: [TITLE].

Review findings:
[FINDINGS]

Address every finding with a recorded disposition: fix it, or rebut it with concrete <<rebuttal evidence>> evidence proving it is not a real issue. Deferral is not a disposition.

Bare disagreement is insufficient. Preserve the manifest entry's intent, <<preserved>>, and unrelated user changes. Add or adjust regression coverage for valid behavioural findings. After the final edit, rerun targeted checks, the <<verification>> [COMMAND_OR_METHOD], and the focused checks [COMMAND]. Do not run the full gate, commit, or push.

Return, for each finding: disposition, rationale, files changed, and verification. Include exact final <<verification>> evidence and focused-check evidence.
```

## Closure review with Y

```text
Verify closure of the review findings for candidate [INDEX]: [TITLE].

Original findings:
[FINDINGS]

Implementer dispositions:
[DISPOSITIONS]

Final diff: [DIFF_OR_PATHS]
Final <<verification>>: [EVIDENCE]
Final focused-check evidence: [EVIDENCE]

Review read-only. Confirm whether each finding is fixed or convincingly rebutted. Check for regressions introduced by the resolution. <<closure confirmation>> Report only remaining or new findings, with severity and evidence. State explicitly when all findings are closed. Do not edit, stage, commit, or push.
```

## Main-agent acceptance record

For each candidate, retain these facts until commitment:

```text
Candidate: [INDEX] [TITLE]
Baseline: [SHA]
Worktree: [WORKTREE_PATH]
<<record fields>>
Implementer: [AGENT]
Reviewer: [AGENT]
Files: [PATHS]
Initial <<verification>>: [COMMAND_OR_METHOD + RESULT]
Initial focused checks: [COMMAND + RESULT]
Findings: [SEVERITY + SUMMARY]
Dispositions: [FIXED / REBUTTED + RATIONALE]
Closure: [RESULT]
Final <<verification>>: [COMMAND_OR_METHOD + RESULT]
Final focused checks: [COMMAND + RESULT]
Commit: <<commit prefix>>([DOMAIN]): [MESSAGE]
Commit SHA: [SHA]
```
