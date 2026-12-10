---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the optimize-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: performance optimization
- `<<discovery subject>>`: major workloads and cost-bearing areas
- `<<apply tests>>`: Apply the amplification, scaling, redundant-work, lifecycle, round-trip, work-conservation, critical-path, reuse, and resource-shape tests.
- `<<design references>>`: optimization-design
- `<<implementer trace>>`: Trace the representative workload, current implementation, and tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes. Preserve the candidate's invariants. Update affected durable docs and regression coverage.
- `<<implementer report>>`: Report exact commands and key output, including evidence that the targeted cost fell and invariants remained satisfied.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, representative workload, cost model, preserved invariants, repository contracts, callers, tests, migrations, runtime behavior, and failure modes. Confirm that the verification surface matches the optimization mechanism and that the evidence establishes the targeted cost reduction.
- `<<rebuttal evidence>>`: code/test/performance
- `<<preserved>>`: its invariants
- `<<closure confirmation>>`: Confirm the targeted cost reduction still holds.

### `<<candidate fields>>`

- representative workload, cost center, evidence category, cost model, proposed optimization, and invariants;
- mechanism-matched verification surface and test impact;

### `<<record fields>>`

```text
Workload: [WORKLOAD]
Cost center and model: [COST_CENTER + COST_MODEL]
Baseline performance evidence: [EVIDENCE]
```
