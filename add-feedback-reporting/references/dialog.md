# Feedback dialog

One component, `FeedbackDialog({ kind, context, onClose })`. Mounting opens it; unmounting
discards it. Build it from the project's shared primitives.

## Copy

| | Bug | Feature |
| --- | --- | --- |
| Heading | Report a bug | Request a feature |
| Title placeholder | a short, concrete example bug title | a short, concrete example request |
| Details placeholder | What happened, and what did you expect? | What would you like to do, and why? |
| Submit | Send report | Send request |
| Success | Bug report #N sent. Thank you. | Feature request #N sent. Thank you. |

Write placeholders in the product's own vocabulary.

Field labels: "Title" and "Details". Validation messages: "Add a title." and "Add the details."
Secondary action: "Cancel". Success action: "Done".

## Opening and focus

- Use a native `<dialog>` with `showModal()` and label it by its heading.
- Record the element that had focus before opening.
- `showModal()` focuses the first focusable control, which is the header's Close button; pressing
  Enter would then close the dialog. Immediately after `showModal()`, focus the title field.
- On unmount, call `close()` and return focus to the recorded opener if it is still connected.

## Form

- `noValidate`; validate on submit.
- Trim both fields. Empty title → title error and focus title. Empty details → details error and
  focus details. Title is checked first.
- Clear a field's error as soon as the user edits that field.
- Enforce the shared length limits with `maxLength`.
- Disable the fields and Cancel while the request is pending; the submit button shows its pending
  state. Ignore repeated submits while pending.
- On failure, show the mapped message in an error status message above the actions and keep the
  user's input.

## Success

Replace the form with a success status message showing the issue number and a single primary "Done"
button. Focus "Done" so Enter dismisses.

## Dismissal

- Close button, Cancel, Done, Escape, and a click on the backdrop all call `onClose`.
- Escape: handle the dialog's `cancel` event, prevent the native close, and call `onClose` so the
  parent state stays the single source of truth.
- Backdrop: a click whose target is the `<dialog>` element itself.
- While a request is pending, ignore Escape and backdrop clicks and disable Close.

## Layout

- Centered panel, width capped around 32rem, full width minus gutters on narrow screens.
- Header: heading left, icon Close button right.
- Details text area about six rows tall, vertically resizable.
- Actions right-aligned: ghost Cancel, primary submit.
- Backdrop uses a translucent token color.

## Entry points

- Corner pair: a small floating surface with two icon buttons (lightbulb = Request a feature,
  bug = Report a bug), each with an accessible name and tooltip matching the menu entries. Render it
  only while the primary panel is collapsed.
- Settings menu: two entries with the same icons and labels, grouped between preferences and
  account actions, sharing the menu's existing action styling. Close the menu, then open the dialog;
  focus restoration targets the menu trigger.
