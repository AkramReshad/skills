---
read_when: Read before creating the opportunity manifest for any codebase-workflow variant.
last_updated: 2026-12-10
---

# Manifest Template

Copy the block below to the manifest path. Replace bracketed fields with task-specific facts. The main agent writes the header and one domain section per non-documentation domain. Each discovery agent fills its own domain section.

```markdown
# codebase security opportunity manifest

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
- actor, action, resource, context and authority evidence;
- boundary walkthrough, enforcement owner and affected callers;
- excess effect, category, observable evidence and impact;
- proposed correction, legitimate effects and safeguards to preserve;
- isolated restricted and permitted cases, expected outcomes and verification method;
```

`Status` applies to accepted candidates only. Repeat the candidate block for every credible candidate in the domain, accepted candidates first, in execution order.
