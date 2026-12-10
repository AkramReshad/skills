---
read_when: Read before writing the issue manifest for the repair-codebase workflow.
last_updated: 2026-12-10
---

# Manifest Template

Copy the block below to the manifest path and replace bracketed fields with task-specific facts.

```markdown
# Repair issue manifest

- Workflow branch: [BRANCH]
- Workflow base: [SHA]

## Execution order

Filled by the main agent in Phase 2: domain/severity groups in final order, each with its status.

- [DOMAIN]/[critical | high | remaining]: planned

## Issues

### [ISSUE_ID] [TITLE]

- Source issue file: [PATH]
- Files and domains: [PATHS]
- Domain slug: [SLUG]
- Category: [CATEGORY]
- Severity: [SEVERITY]
- Evidence: [EVIDENCE]
- Trigger: [CONCRETE_TRIGGER]
- Consequence: [CONSEQUENCE]
- Fix guidance: [VALIDATED_INDUSTRY_STANDARD_FIX]
- Verification: [VERIFICATION]
- Group: [DOMAIN]/[critical | high | remaining]
```

Repeat the issue block for every validated issue. Issue IDs are stable for the whole run.
