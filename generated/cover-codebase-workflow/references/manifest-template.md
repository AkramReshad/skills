---
read_when: Read before creating the opportunity manifest for any codebase-workflow variant.
last_updated: 2026-12-10
---

# Manifest Template

Copy the block below to the manifest path. Replace bracketed fields with task-specific facts. The main agent writes the header and one domain section per non-documentation domain. Each discovery agent fills its own domain section.

```markdown
# codebase coverage opportunity manifest

- Workflow branch: [BRANCH]
- Workflow base: [SHA]

## Execution order

Filled by the main agent in Phase 2: accepted candidate IDs in final order.

## [DOMAIN_INDEX]. [DOMAIN]

- Domain slug: [SLUG]

### Areas examined

- [AREA]: [EVIDENCE]

### Candidates

#### [DOMAIN_INDEX].[N] [TITLE]

- Decision: accept | reject | defer. [REASON]
- Status: planned
- Files and domains: [PATHS]
- contract, callers relying on it, gap category, and evidence;
- proposed tests, test surface, and the mutations they catch;
- preserved production behaviour and ownership;
- mutation verification and test impact;
```

`Status` applies to accepted candidates only. Repeat the candidate block for every credible candidate in the domain, accepted candidates first, in execution order.
