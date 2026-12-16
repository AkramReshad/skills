---
read_when: Read with the shared agent prompts before delegating secure-codebase workflow tasks.
last_updated: 2026-12-16
---

# Variant Prompt Values

- `<<kind>>`: codebase security
- `<<discovery subject>>`: established security policies and controls
- `<<apply tests>>`: Apply SECURITY.md to repository artifacts and isolated local fixtures only. Use synthetic data, omit sensitive values from every artifact, and never probe live systems. During workflow discovery, record decisions in the manifest without starting the interactive design discussion.
- `<<design references>>`: SECURITY.md and SECURITY-DESIGN.md
- `<<implementer trace>>`: Identify the policy source, control owner, supported callers, configuration and observable effects.
- `<<implementer rules>>`: Preserve unrelated changes, authorized behaviour and existing safeguards. Run new cases against the baseline before production edits. Keep coverage-only changes confined to tests, fixtures and affected documentation. Stop if policy needs clarification.
- `<<implementer report>>`: Give safe commands and sanitized before/after results for restricted and permitted cases, including effects and focused checks.
- `<<reviewer verification>>`: Compare the diff to the cited policy and baseline. Verify both outcomes through the real control, allowing existing tests or a single test with both assertions. Check that fixtures and evidence contain only synthetic values. Use isolated local checks only and filter sensitive output before display, including removed lines.
- `<<rebuttal evidence>>`: sanitized policy, code or test
- `<<preserved>>`: the established policy, existing safeguards, authorized behaviour, evidence redaction and test isolation
- `<<closure confirmation>>`: Confirm both cases still exercise the control and preserve the required effects. Filter sensitive output before display and keep checks isolated.

### `<<candidate fields>>`

- policy source, protected resource or data, and required behaviour;
- control owner, enforcement point and affected callers;
- control or coverage gap, evidence and impact;
- proposed outcome, scope and preserved behaviour;
- isolated restricted and permitted cases, expected effects and verification command or method;

### `<<record fields>>`

```text
Policy and enforcement point: [SOURCE + SYMBOL]
Gap and impact: [CONTROL OR COVERAGE + EFFECT]
Baseline restricted and permitted cases: [SANITIZED RESULTS]
```
