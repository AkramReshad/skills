---
name: improve-codebase-performance
description: "Find performance improvement opportunities in a codebase, informed by project domain language in UBIQUITOUS_LANGUAGE.md and repo architecture docs such as docs/codebase_domains.md and docs/codebase_architecture.md. Use only when explicitly invoked as $improve-codebase-performance or by name. Do not invoke automatically for related codebase work."
---

# Improve Codebase Performance

Surface performance friction and propose **optimization opportunities** — implementation changes that reduce the cost of representative workloads while preserving behaviour. The aim is efficiency and scalability.

## Glossary

Use these terms consistently when discussing performance. Preserve repo-local and domain vocabulary where it is already canonical. Full definitions in [LANGUAGE.md](LANGUAGE.md).

- **Workload** — a representative execution path whose cost matters, such as a request, query, ingestion run, test suite, build, or scheduled job.
- **Cost** — a resource consumed by a workload: latency, database or network round trips, CPU, memory, allocations, bytes, process starts, or repeated setup.
- **Cost center** — the code or operation responsible for a meaningful share of a workload's cost.
- **Cost model** — how and why cost grows with workload size, frequency, or lifecycle.
- **Amplification** — cost multiplied per row, request, instrument, provider, test, build, or other repeated unit.
- **Critical path** — the dependent operations that determine workload completion time.
- **Optimization** — an implementation change that reduces cost while preserving the workload's invariants.
- **Invariant** — behaviour that must remain unchanged: results, ordering, isolation, transaction semantics, error modes, freshness, or determinism.
- **Verification** — evidence that the optimization reduced its targeted cost while preserving invariants.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **Amplification test**: identify where cost multiplies. A small cost repeated per row, request, or test can dominate the workload.
- **Scaling test**: determine how cost changes as the workload grows. Structural evidence such as N+1 queries or quadratic iteration is sufficient to surface a candidate.
- **Measurements are one form of evidence.** Concrete code structure and a credible cost model can establish a performance problem before a benchmark exists.
- **Verification matches the mechanism.** Query count, operation count, allocation volume, setup frequency, throughput, or wall time may be the right surface.

This skill is _informed_ by the project's domain language and architecture docs. `UBIQUITOUS_LANGUAGE.md` gives names to workloads and data, while repo-local `docs/codebase_domains.md` and `docs/codebase_architecture.md` show the runtime shape and domain ownership.
