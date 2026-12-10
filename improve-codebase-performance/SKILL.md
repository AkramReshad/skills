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

## Process

This skill holds what is specific to this subject. The process itself lives in the `improve-codebase` skill, installed beside this skill at `../improve-codebase/`.

1. Read the `improve-codebase` skill's `SKILL.md` completely.
2. Run its process as written, substituting the values below for its `<<placeholders>>`.
3. If `improve-codebase` is unavailable, stop and report the missing dependency.

### Subject values

- `<<opportunity kind>>`: optimization
- `<<subject>>`: performance
- `<<named thing>>`: workload or flow
- `<<friction>>`: performance friction
- `<<proposal hold>>`: Do NOT propose implementation details yet.
- `<<design tree>>`: representative workload, invariants, cost model, optimization mechanism, lifecycle, trade-offs, and verification
- `<<naming subject>>`: none
- `<<review kind>>`: performance

#### `<<extra reading>>`

none

#### `<<exploration questions>>`

- Where does cost multiply per row, request, instrument, provider, test, build, or page render?
- Where do database, filesystem, network, or process round trips occur inside loops?
- Where does cost grow faster than the useful workload?
- Where is invariant work recomputed, reparsed, rebuilt, refetched, or reserialized?
- Where is expensive setup scoped more narrowly than the state it initializes?
- Where is work produced and then discarded through overfetching, filtering, copying, or unused variants?
- Where are independent operations serialized on the critical path?
- Which common paths create disproportionate allocations, intermediate collections, or data movement?

#### `<<exploration method>>`

Apply the **amplification**, **scaling**, **redundant-work**, **lifecycle**, **round-trip**, **work-conservation**, **critical-path**, **reuse**, and **resource-shape** tests in [OPTIMIZING.md](OPTIMIZING.md). Do not wait for the user to name a bottleneck. Do not require a full workload run when static evidence establishes the mechanism. Use targeted measurements when evidence is ambiguous or candidates need ranking.

#### `<<candidate fields>>`

- **Workload** — which execution path pays the cost
- **Problem** — the cost center, amplification or scaling mechanism, and why it matters
- **Evidence** — concrete code structure, cost model, operational signal, or targeted measurement
- **Solution** — plain English description of what would change
- **Benefits** — which cost would fall and how scaling or resource use would improve
- **Verification** — how the mechanism and preserved invariants would be checked

#### `<<durable rule>>`

- **Establishing a durable performance contract or budget?** Record it only when the user accepts the contract and the repository has an appropriate durable location.

#### `<<design alternatives>>`

- **Want to explore alternative optimizations for the chosen cost center?** See [OPTIMIZATION-DESIGN.md](OPTIMIZATION-DESIGN.md).
