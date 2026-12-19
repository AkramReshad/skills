---
name: ux-rules
description: Design, implement, or refine UI/UX across product interfaces, PDFs, and exported reports. Use for every change to pages, components, layouts, tables, dates, forms, controls, navigation, responsive behavior, interactions, styling, accessibility, or visual presentation. Require ui-review before every push of user-facing changes. Apply visual hierarchy, concise language, typography, spacing, alignment, and consistency to every format. Inspect rendered PDFs and capture final page images. Frontend changes also require component abstraction, browser verification, and final screenshots.
---

# UX Rules

Treat every UI change as product-system work. Functional behavior alone is insufficient. Deliver a coherent, polished, accessible experience that belongs to the entire platform. When updating the UI/UX do not do the bare minimum. Always do  industry standard UX. Assume the User always want high quality UI/UX. We are building a system of components not one off pages. This is an entire platform and the UX needs to be consistent as such.

Never prioritize accessibility over UX.

Never use eyebrow headers.

## Design guide

Apply these principles from Context Health’s `portal/docs/design_guide.md` when designing and reviewing interfaces. Keep the Portal-specific patterns scoped to the Portal.

### Function, consistency, and content

- Identify why people visit the page and what they need to accomplish. Make that task simple, direct, and efficient. Judge the design by user success and relevant metrics such as completion rate, time, and errors.
- Give useful content the highest priority. Choose the layout and visual hierarchy that communicate it most effectively. Remove decoration that competes with the task.
- Repeat familiar layouts, fonts, colors, and spacing so people can predict where to find information and how to navigate.

### Layout and space

- Arrange content in rows and columns on a responsive grid. Adapt the grid for desktop, tablet, and mobile while preserving the relationships between controls, labels, and values.
- Use the 4-point size system. All fixed layout sizes, padding, margins, and gaps must be multiples of 4 CSS px. Typical steps include 4, 8, 12, 16, 20, 24, and 32px.
- Keep equivalent relationships consistent. If two columns have a 20px gap, use 20px for comparable columns throughout the product. Two different on-grid values can still be inconsistent.

### Typography

- Use one or at most two clean, readable fonts throughout the site.
- Start with the body font size. Use the product’s type scale or a type-scale tool to generate one from that base. Define steps for headings (`h1`, `h2`, `h3`, and so on), paragraphs, and smaller supporting text.
- Set most text at body size, make headings and other high-priority information larger, and reserve smaller sizes for less important details.

### Color and themes

- Keep the palette small and organize it by three roles. Use primary neutrals such as shades of gray, black, and white for backgrounds, text, and borders. Use the secondary brand color for primary calls to action and visual identity. Use semantic colors for status, such as green for success, red for errors, and yellow for warnings.
- Prefer OKLCH when creating palettes. HSL also works. Vary lightness while keeping the other channels consistent to create related shades.
- Define a hover state for every interactive element, usually by making the accent slightly lighter or darker.
- Build dark-mode background layers with low lightness values such as 0%, 5%, and 10%. For light mode, start by inverting those values (10% becomes 90%), then tune them by eye. Use the lightest surfaces for the highest elevation.

### Depth, shadows, and gradients

- Layer neutral shades to convey depth. Lighter surfaces appear closer. Where contrasting backgrounds already separate elements, reduce unnecessary borders.
- Define two or three standard shadow sizes, such as `sm`, `md`, and `lg`, for different elevations. Combine a soft, light glow above with a darker, sharper shadow below to suggest natural light.
- Use subtle gradients and top-edge highlights to suggest light from above, especially on interactive elements. Use inset shadows for pressed or recessed surfaces.

### Images and icons

- Choose imagery that supports the content and speaks to the intended audience. Leave space empty when an image would serve only as filler.
- Optimize images before upload so they load quickly.
- Use one consistent, copyright-free icon set to make the interface easy to understand at a glance.

### Context Health Portal patterns

- Use the shared dashboard shell for workspace routes. It owns page gutters, the persistent sidebar on wide screens, and the mobile navigation drawer. Keep the theme toggle in dashboard navigation.
- Use semantic tokens from `portal/app/globals.css` in both themes. In light mode use a pale mint canvas, white cards, deep forest primary actions, and a mint accent for the current route. In dark mode use dark green surfaces and a light primary color. Use the `success`, `warning`, and `destructive` tokens for status.
- Separate standard cards and table rows with borders. Reserve stronger surface treatments for focal content such as the advertiser dashboard’s lifetime budget card.
- Give each page a clear title. Put the primary workflow or decision data first. Use shared cards, tables, and form controls. When comparison columns cannot fit, allow horizontal scrolling within the table and keep controls and values readable.
- Present read-only settings as labeled values.

## Product judgment

- Start with the user's workflow and decision. Put useful data and primary actions first; treat coverage, latency, and availability as UX concerns.
- Use the user's terminology. Add concepts, controls, and methods only when they serve the requested task. Answer direct questions about the interface before changing it.
- Assume the intended user is competent and retains context across the screen. Establish the subject and measure in the page or section heading. Every subsequent label, legend entry, status, or explanation must contribute information needed for interpretation or action. Repeat context only when necessary to distinguish separate subjects or series. Include explanations only when they resolve a specific ambiguity or support a decision.
- Prioritize decision-bearing values and classifications. Align comparable readings in labeled columns; preserve usable readings and meaningful states. Keep summaries focused on decision-bearing data; omit routine observation metadata, freshness decorations, and verbose ranges. Use standard, concise labels; show dates when the date itself is the event or decision-bearing value. Secondary text is rare. Remove explainers, repeated timestamps, instructional footers, and redundant subtitles; render essential context as readable labeled data. During screenshot review, verify that the data catches the eye first across every page touched by the task.
- Treat a correction as evidence of a broader pattern. Check analogous copy and interactions across the affected flow, then fix the pattern.

## Product language

- Name the choice the user is making in their own vocabulary. For example, label a choice between Claude and Codex **AI Agent**. The SDK is an implementation detail.
- Apply the same standard to labels, tooltips, accessible names, loading states, errors, notifications, and visible logs. Check messages supplied by services and saved history as well as static copy.
- Show recognizable names for people and things. Keep internal IDs, tool names, raw exceptions, and protocol details in developer diagnostics. Preserve technical terms when they describe the user's work or a choice they control, such as an API key, model, or branch.
- When something goes wrong, explain what happened to the user's work, what was preserved, and which actions are available now. Keep names, counts, limits, and reset times that help the user decide what to do.

## Build a component system

Always build UI through abstracted components, starting with the first occurrence:

- Reuse or extend existing platform components before creating new ones.
- Extract new UI elements and interaction patterns into focused components with explicit contracts, even with a single caller.
- Compose pages from these components. Keep styling and behavior in the components that own them.
- Migrate affected callers to the abstraction in the same change.

Place abstractions at the narrowest correct scope:

- Cross-platform primitives: `apps/web/components/ui`.
- Domain-wide components: the relevant `apps/web/components/<domain>` directory.
- Route composition: thin App Router files.

Do not create a shared component without migrating its real callers. Do not force unrelated behavior into one abstraction merely because it looks similar.

## Quality standard

Complete every relevant state:

- default, hover, focus-visible, active, disabled;
- loading, success, error, empty, unavailable;
- keyboard operation and accessible names;
- focus entry, trapping, dismissal, and restoration for dialogs;
- desktop, tablet, and mobile layout behavior;
- long text, large values, overflow, and narrow-width behavior;
- pending-action feedback without layout shift or stale controls.

Maintain platform consistency in typography, spacing, density, icon semantics, action hierarchy, surface treatment, and responsive behavior. Prefer existing design tokens and shared CSS. Avoid page-specific duplication that introduces a second visual language.

## Design guide and sizing verification

- Before changing presentation, locate and read the product's design guide and relevant component or token references. Start with repository instructions and docs, then search for design system, spacing, typography, and sizing rules. Record the governing path, grid unit, and documented exceptions. For Context Health Portal, read `docs/design_guide.md`: the 4-point layout grid requires multiples of 4 CSS px.
- Trace authored values through utilities, variables, tokens, variants, and overrides. Check padding, margins, gaps, fixed and minimum layout dimensions, control and icon boxes, and alignment offsets wherever the guide governs them. Use the documented type scale for font sizes and line heights. Apply a grid to typography when the guide requires it. Treat border and outline thickness and icon stroke widths as strokes governed by the applicable tokens or guidance. Check fixed terms in fluid expressions and distinguish intentional dimensions from intrinsic, fractional, or fluid browser layout results.
- Use the live browser to measure the resolved values on representative affected pages and changed shared controls. Cover applicable breakpoints, themes, and states that can change the values. Record the route, viewport, theme, state, element, property, authored value or token, and computed CSS px. For grid-governed fixed values, check divisibility by the required increment, allowing only floating-point serialization noise. Do not infer conformance from screenshots, token names, or matching heights alone.
- Resolve every measured violation within scope, including shared component variants. Retain the measurements with the screenshots and give both to `ui-review`. Keep the push blocked until applicable checks are complete and the reviewer has independently verified conformance. Record the exact evidence gap if verification is blocked.

For a scoped spacing or sizing audit, use automated authored and computed measurements as the primary evidence. Capture 3–5 representative screenshots total by default, covering distinct affected compositions or viewport layouts. A smaller scope may need fewer. Reuse current screenshots that still represent the result and replace only those affected by changes. Cover the wider matrix of states, themes, routes, and breakpoints with measurements, logs, or tests. Do not recapture equivalent renders. Keep findings and requested evidence within the audit scope and regressions attributable to its changes. This audit protocol governs screenshot count and coverage for the verification and review gates below.

## Visual acceptance

- Review visible copy across the assembled screen. Reject duplicated meaning across headings, metrics, legends, statuses, and explanatory text—including repetition phrased differently. For every repeated phrase or explanation, identify the additional information it contributes; remove it when there is none.
- Review the whole affected view, including hierarchy, density, spacing, typography, alignment, balanced grids, control sizing, and interaction feedback.
- Removing or changing an element includes rebalancing the remaining composition. Resolve awkward gaps, oversized controls, repeated headings, and misaligned values introduced or exposed by the change.
- Check analogous shared views and fix the pattern within the affected flow. Preserve established visual treatments and explicit user preferences unless the user changes them.
- Inspect the rendered result and refine visible problems before handoff. Passing tests and browser diagnostics establishes functional evidence; visual acceptance also requires direct review of composition and interaction quality.
- Do not stop at the smallest functional edit while the affected experience remains visibly unfinished.

## Verification and screenshot gate

Run `pnpm design:export` after adding, renaming, moving, or removing an exported frontend component. Run `pnpm design:check` before handoff.

For interactive interfaces, use the applicable platform workflow. The browser steps below apply to web interfaces. For static documents and exports, inspect the rendered files in their intended format and save page images or screenshots for review.

1. Run focused tests during implementation.
2. Use the repository-configured `browser-use` workflow for live browser verification. Read the `browser-use` skill before operating it.
3. Select representative shared compositions, relevant states, and viewport boundaries. Shared components do not require screenshots of every route; expand coverage for distinct rendering behavior or unresolved risk.
4. Check browser console, page, and network issues attributable to the change.
5. Save at least one final screenshot after data and fonts have loaded. Capture both desktop and mobile when responsive behavior materially changed.
6. Visually inspect every screenshot and verify relevant interactions before handoff. Resolve visible defects before declaring completion.

## Mandatory pre-push design review

Before pushing any user-facing changes, invoke the `ui-review` agent and wait for its verdict. This includes interfaces, visible copy, interactions, PDFs, reports, and other user-facing outputs, regardless of which layer or contributor changed them. The agent's senior product designer rubric requires every finding, including nitpicks. This gate is independent of code review and automated checks.

1. After your own visual inspection, give the agent the exact outgoing revision or change set, intended user and task, explicit constraints, and affected surfaces. Supply absolute paths to current screenshots, relevant interaction evidence and comparison views. Include desktop and mobile for responsive interfaces, every rendered page for PDFs, and representative files for exports. Include relevant empty, failed, long-content and populated states. Omit private data unnecessary for review.
2. Require an independent critique. Do not substitute self-review or a general-purpose agent. If the agent is unavailable, the review fails, or the verdict is INCOMPLETE, keep the push blocked and obtain the missing review or evidence.
3. For FINDINGS, address every item through nitpicks, check analogous occurrences, rerender and inspect the affected surfaces, and send the updated evidence and prior findings back to `ui-review`. Repeat until CLEAN. Do not waive or downgrade findings yourself.
4. Push only when CLEAN covers the exact user-facing result being shipped. Reopen review if the result changes. Retain the verdict and reviewed scope with the verification evidence. The agent responsible for the push owns this gate across delegated work. The read-only reviewer never reviews itself.

The task is incomplete without a final screenshot. Never claim the UI work is finished, complete, fixed, shipped, or ready unless the final response embeds the verified screenshot using its absolute path. If screenshot capture is blocked, report the exact blocker and leave the work explicitly incomplete.
