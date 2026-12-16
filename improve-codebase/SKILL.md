---
name: improve-codebase
description: "Shared process of the improve-codebase-<subject> skills (architecture, contracts, coverage, dead-code, ergonomics, error-handling, performance, readability, security, typing): explore a codebase, present numbered candidates, then grill the chosen candidate with the user. Use only when one of those improve-codebase-<subject> skills directs you here. Do not invoke directly or automatically."
---

# Improve Codebase

This is the process every `improve-codebase-<subject>` skill runs. A subject skill supplies the vocabulary, the tests, the questions that guide exploration, and the fields each candidate reports.

## Subject values

The invoking subject skill defines a value for every `<<placeholder>>` in this file. `LANGUAGE.md` and the other reference files named here are the subject skill's own files.

- Substitute each value wherever its placeholder appears.
- A placeholder whose value is a list stands for every item in that list.
- A value of `none` means the subject has no such element. Omit the list item or sentence that contains the placeholder and keep the rest.
- If no subject skill invoked this process, stop and ask which subject to run.

## Process

### 1. Explore

Read existing documentation first:

- `UBIQUITOUS_LANGUAGE.md` at the workspace root
- `{repo}/docs/codebase_domains.md`
- `{repo}/docs/codebase_architecture.md`
- <<extra reading>>

If any of these files don't exist, proceed silently — don't flag their absence or suggest creating them upfront.

Then walk the codebase. Use subagents only when the user explicitly asks for parallel agent work. Don't follow rigid heuristics — explore organically and note where you experience friction:

- <<exploration questions>>

<<exploration method>>

### 2. Present candidates

Present a numbered list of <<opportunity kind>> opportunities. For each candidate:

- **Files** — which files/modules are involved
- <<candidate fields>>

**Use `UBIQUITOUS_LANGUAGE.md` vocabulary for the domain, repo architecture docs for module/domain placement, and the subject skill's `LANGUAGE.md` vocabulary for <<subject>>.** If `UBIQUITOUS_LANGUAGE.md` defines a domain concept, name the <<named thing>> after that concept instead of inventing a file-shaped name.

**Architecture doc conflicts**: if a candidate contradicts repo architecture docs or conventions, only surface it when the <<friction>> is real enough to warrant revisiting the documented shape. Mark it clearly and explain what changed.

<<proposal hold>> Ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, drop into a grilling conversation. Walk the design tree with them — <<design tree>>.

Doc updates happen only when the user has asked for implementation or explicitly authorizes doc edits:

- **Naming <<naming subject>> after a domain concept not in `UBIQUITOUS_LANGUAGE.md`?** Add the term there only when it is meaningful to product/business/domain experts, preserve the existing table style, and update the last-updated date.
- **Sharpening a fuzzy domain term during the conversation?** Update `UBIQUITOUS_LANGUAGE.md` or its flagged ambiguities only with user agreement.
- **Changing repo structure, module ownership, or architecture behavior?** Update `{repo}/docs/codebase_domains.md` and `{repo}/docs/codebase_architecture.md` when the change affects those docs.
- <<durable rule>>
- **User rejects the candidate with a load-bearing reason?** Offer to record it in the relevant architecture/conventions docs only when future <<review kind>> reviews would otherwise re-suggest the same thing. Skip ephemeral reasons and self-evident ones.
- <<design alternatives>>
