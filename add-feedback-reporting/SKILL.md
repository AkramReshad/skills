---
name: add-feedback-reporting
description: Add in-app "Request a feature" and "Report a bug" reporting that files GitHub issues from a signed-in web application. Use when a project wants user feedback, bug reports, or feature requests filed as GitHub issues, or when explicitly invoked as $add-feedback-reporting.
---

# Add Feedback Reporting

Signed-in users file a bug report or feature request from the application. The backend creates one
labelled GitHub issue in the project's repository and returns its number; the UI confirms with that
number. Implement it through the project's existing layers, components, and conventions.

## Prerequisites

Confirm each before writing code. If any is missing, stop and report which ones; do not build them as
part of this skill.

- Authenticated sessions: an API dependency that resolves the signed-in user (id and username).
- A protected mutation pattern for state-changing requests (CSRF token, origin check, or equivalent).
- Typed backend settings loaded from the environment, and a runtime secret delivery path for
  deployed environments (secret store, rendered env file, platform secrets).
- A shared outbound HTTP client convention.
- Shared UI primitives: button, icon button, text field, text area, status/alert message.
- A web data layer for mutations (API client functions plus mutation hooks or equivalent).
- A persistent settings or account menu, and a primary layout where a corner action can live.

Read the project's AGENTS.md, architecture, typing standards, design conventions, and component
catalog before starting.

## Contract

### Endpoint

`POST /feedback`, signed-in only, protected like every other mutation. Respond `201` with
`Cache-Control: no-store`.

Request:

| Field | Rule |
| --- | --- |
| `kind` | `"bug"` or `"feature"` |
| `title` | trimmed, 1–120 characters |
| `description` | trimmed, 1–5000 characters |
| `context` | object; every field nullable |
| `context.<subject>` | the identifier of whatever the user is working on (document, lesson, project), when there is one |
| `context.viewport` | `"<width>x<height>"`, digits only, at most 5 per side |
| `context.user_agent` | at most 512 characters |

Add other context fields only when they identify state a maintainer needs to reproduce a problem
(selected model, mode, workspace). Do not send anything the user did not see.

Response: `{ "number": <issue number> }`.

### Failures

| Code | Status | When |
| --- | --- | --- |
| `feedback_unavailable` | 503 | Settings missing; GitHub 5xx or 429; network or timeout failure |
| `feedback_error` | 502 | GitHub 4xx other than 429; unreadable GitHub response |

Use the project's existing error envelope and register both codes wherever the web client maps API
error codes to messages. Log the underlying cause server-side; never return GitHub's response body
to the client.

### Issue

- Title: the trimmed title.
- Labels: `bug` + `user-report` for bugs; `enhancement` + `user-report` for features.
- Body: the description, a `---` rule, then a two-column context table:

  ```markdown
  | Context | |
  | --- | --- |
  | Reporter | <username> (`<user id>`) |
  | <Subject> | `<id>` or None |
  | Viewport | 1440x900 or None |
  | Browser | <user agent> or None |
  ```

- Never include the reporter's email address or any credential. The username and id are enough to
  find the account.
- Escape or neutralize `|` and newlines inside table cells so user input cannot break the table.

### Settings

| Key | Rule |
| --- | --- |
| `GITHUB_FEEDBACK_REPOSITORY` | `owner/name` |
| `GITHUB_FEEDBACK_TOKEN` | secret |

Both are required together; one without the other is a configuration error at startup. With
neither, the application starts and the endpoint returns `feedback_unavailable`. Add both keys to
`.env.example` with empty values, to the runtime secret allowlist, and to the operations
documentation. See [references/github-issues.md](references/github-issues.md) for the token.

## Backend

Follow the project's dependency direction (routes → services → adapters/repositories → domain).

1. **Domain:** feedback kind, context, report, issue (title, body, labels), submitted (number), the
   failure type with both codes, and an `IssueTracker` protocol with
   `create(issue) -> Result[submitted, failure]` (or the project's result convention).
2. **Adapter:** a GitHub issue tracker built on the shared HTTP client. Implement the request and
   status mapping in [references/github-issues.md](references/github-issues.md). Own the client's
   lifecycle (close on shutdown).
3. **Service:** build the issue from the reporter and report (title, labels, body with context
   table) and call the tracker. Keep body formatting here, not in the route or adapter.
4. **Settings and wiring:** a grouped `github_feedback` setting that is present only when both keys
   are set. Construct the tracker and service lazily; when unconfigured, the dependency raises the
   project's unavailable error, which maps to `feedback_unavailable`.
5. **Route:** the endpoint above, using the signed-in-user and protected-mutation dependencies;
   transport schemas validate the request and convert to the domain report.

## Web

1. **Domain:** kind, context, and the title/description limits as shared constants.
2. **API client:** `submitFeedback` posts the snake_case body and parses the response into the issue
   number; the project's error mapping handles the two failure codes.
3. **Mutation hook:** wraps the client with the project's protected-mutation helper.
4. **Dialog:** one component for both kinds. Implement every behavior in
   [references/dialog.md](references/dialog.md).
5. **Entry points:**
   - The settings/account menu gets "Request a feature" and "Report a bug" entries, grouped
     together and separated from account actions such as sign out.
   - A corner pair of icon buttons (lightbulb, bug) appears bottom-right whenever the primary side
     panel or chat is collapsed, so the corner never collides with an open panel. If the layout has
     no collapsible panel, place the pair bottom-right where it does not overlap primary controls.
   - Both appear only for signed-in users. Opening from the menu closes the menu first.
   - The open dialog receives the current context (subject id and any other context fields).
6. **Styles:** dialog, backdrop, and corner pair use existing tokens; add a backdrop color token if
   the system has none. Register stylesheets the way the project does.
7. **Catalog:** record new exported components in the design catalog and run the design export and
   check gates.

## Documentation

Update the project's operations or deployment documentation with the two settings keys, the token
requirements, and the labels. Update the API documentation if the project keeps one.

## Tests

Add only high-signal regression tests:

- A bug report files one issue with the bug labels, the trimmed title, the description first, the
  reporter's username and id, and no email address.
- A feature request is labelled as an enhancement; a missing subject renders as None.
- An unconfigured application returns `feedback_unavailable`.
- The endpoint rejects a request without the mutation protection and files nothing.
- Adapter: 201 returns the number; 5xx and 429 map to unavailable; other 4xx and malformed bodies
  map to error; transport failures map to unavailable.
- Settings: one key without the other fails validation.
- Dialog: empty submit shows both field errors and focuses the first invalid field; a successful
  submit shows the issue number; a failure shows the mapped message and keeps the input.
- Settings menu: both entries open the dialog with the right kind; the tab order still reaches
  every menu item.

Native `<dialog>` `showModal`/`close` may be missing in the test DOM; stub them in the test setup.

## Verification

1. Run the project's full gate.
2. Live browser check, signed in, desktop and mobile widths:
   - collapse the primary panel and confirm the corner pair; open each kind from the corner and from
     the settings menu;
   - submit empty to see validation; submit a real report and confirm the success state and number;
   - confirm focus entry, Escape, backdrop click, and focus restoration;
   - check console, page, and network issues.
3. Confirm the filed issue with `gh issue view <number> -R <owner/name>` (title, labels, body, no
   email), then close it as not planned with a comment that it was a verification report.
4. Save and inspect final screenshots of the corner pair, the dialog with validation, the success
   state, and the settings menu entries.
5. After deployment, repeat steps 2–3 against the deployed environment.
