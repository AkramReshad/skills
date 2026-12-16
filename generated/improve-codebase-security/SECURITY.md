# Assessing Security Controls

Use [LANGUAGE.md](LANGUAGE.md) for evidence and decision terms. Work from repository code, configuration, documentation and isolated tests. Never probe deployed systems, use real credentials or copy sensitive values.

## Establish the rule

For each applicable area, cite the policy source and the component that enforces it. Follow the repository's ownership boundaries. Check shared middleware, inherited settings and existing test helpers before concluding a control or assertion is absent.

| Area | Evidence to compare |
| --- | --- |
| Identity and sessions | Required identity state, session lifecycle and expected behaviour on expiry |
| Authorization and isolation | Approved roles, resource ownership, tenant scope and permitted effects |
| Data handling | Classified fields, retention rules, serialization, log redaction and audit requirements |
| Input handling | Declared input constraints, validation decisions and effects on stored state |
| Configuration and delivery | Approved defaults, service privileges, dependency policies and build permissions |
| Failure handling | Required behaviour when a dependency cannot provide a decision, including audit output |

## Decide

- **Accept** a demonstrated control gap with a bounded correction and isolated verification. Accept coverage alone when an important policy outcome lacks a direct assertion. Identify which kind applies.
- **Reject** when an existing control and tests already establish the outcome, the area is out of scope, or the proposal rests on preference alone.
- **Defer** when policy sources conflict, intent or runtime context is unknown, or safe verification is unavailable. Record the specific missing decision or evidence.

## Verify

Specify the fixture, action, expected decision and observable effects for each case. Use the real control with synthetic inputs and local substitutes for external dependencies. Assert the relevant state or output directly. A generic error could come from unrelated setup.

For example, if policy requires an audit event to retain an operation ID and omit a private field, pass a synthetic event through the actual audit formatter. Assert the private marker is absent from the emitted record and the operation ID is present. Dropping the whole event fails the second assertion.
