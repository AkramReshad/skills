---
name: workspace-notes
description: Create a concise learning note in the current workspace's notes/ directory with a clear filename. Use when the user says "add that to notes", "note that", "write that down for future reference", "looks like you learned something useful while doing the work please write it down for future reference", or similar requests to capture learnings.
---

# Workspace Notes

## Workflow

1. Identify concrete learnings useful to future sessions: discoveries, project behavior, technical decisions and their rationale, and user preferences. Default to zero notes. Keep only a lesson that changes what a competent fresh agent does on a different future task. Name the recurring situation and the costly mistake or rediscovery the note prevents. Apply all four checks:
   - **Generalizes.** It remains true after removing incident specifics such as dates, run IDs, and values from one run. If nothing remains, it is a log entry.
   - **Not obvious.** A competent agent reading the code at the point of use would not already do it or infer it.
   - **Has a consequence.** Ignoring it produces a wrong result or a costly detour, and you can name which.
   - **Actionable.** It can be stated as "When <situation>, <fact or rule>, because <reason>." If any part cannot be filled, do not write the note.

   Exclude generic verification instructions and temporary status updates such as progress reports, pending work, test-run totals, and completion reports. Write each learning with enough context to remain useful after the original task is finished, without requiring knowledge of that session’s history or organization.
   Preserve the mechanism and the remedy. For example, keep the fact that local tests install dependencies which the production image omits. Drop the name of the job that failed today. Drop local checkout defects, unresolved observations, generic engineering advice, and task coordination details.

2. If no learning qualifies, stop without writing. Otherwise create a new Markdown file under `notes/` in the current workspace.
3. Use a descriptive, snake_case filename (e.g., `admin_routing_and_ai_toggle.md`).
4. Write short, succinct, actionable content that future AI agents can use. Each note should capture one focused learning or reusable insight in a few bullets, at most 150 words. Split distinct insights into separate notes.
5. Write every note in ASD-STE100 Simplified Technical English. Use sentences of at most 20 words, the active voice, the simple present or simple past tense, and only the modal verbs can, must, and will. Do not use semicolons, contractions, Latin abbreviations, perfect or progressive tenses, phrasal verbs, or noun clusters of more than 3 nouns. Write 1 instruction in each sentence.
6. After writing the notes, run `scripts/ste_lint_notes.py` from this skill's directory on each note file that you created or updated, from the workspace root: `python3 <skill directory>/scripts/ste_lint_notes.py notes/<file>.md ...`. The script runs `ste-lint` and does not apply the `exclude` patterns of the workspace config. Fix every reported problem and run the script again. Repeat until the exit code is 0. Do not finish with a note that fails.
7. After the lint passes, reread each note as a human reader. Each note must read as natural, grammatical English. Each sentence must have a clear subject and verb, use full words, and make sense without the other notes or the session history. Linter-driven rewrites often produce broken English that still passes: clipped fragments, dropped articles (a, an, the), strings of nouns, and unclear references. Rewrite every such sentence in plain, complete wording, then run the lint script again. A note passes only when the linter reports no problems and a person can understand it on the first read.

## Example Output Template

```md
# <Short Title>
- <concise description>

```

## Conventions
- Record established project decisions and preferences directly, including their rationale when known. Omit personal attribution and the conversational exchange that produced them. Distinguish an adopted direction from an idea being explored: guesses, proposals, questions, and tentative thoughts should not become durable guidance unless they are subsequently adopted or validated.
- When creating notes, do not read or check existing notes. Do not worry about duplication; save the notes.
- Keep notes short and skimmable.
- Prefer bullets over paragraphs.
