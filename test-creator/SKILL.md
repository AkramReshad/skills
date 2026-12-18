---
name: test-creator
description: Create, revise, and update high-signal automated tests for application behavior. Use when implementation work needs new regression coverage, existing tests must change with an intentional contract change, or a failing test needs correction. Do not use for suite-wide audits, pruning, or deletion campaigns; use maintain-test-suite instead.
---

# Test Creator

Create the smallest set of tests that protects the changed behavior with clear failure signals and low maintenance cost.

## Priorities

1. Regression sensitivity. Each test must detect a plausible production defect.
2. Behavioral fidelity. Assert externally observable contracts, not incidental implementation.
3. Suite economy. Add no test whose protection already exists at an equal or stronger boundary.
4. Diagnostic clarity. A failure should identify the broken behavior without extensive investigation.

## Test-Worthiness Gate

Before adding a test, answer:

- What behavior, invariant, or failure mode does it protect?
- What plausible incorrect implementation would make it fail?
- Where is the same contract already tested?
- What is the lowest sufficient boundary for proving it?

Search nearby and domain-relevant tests before writing. If retained coverage already rejects the same defect, do not add another test. Do not create tests merely because a function, branch, file, or code change exists.

## Workflow

1. Read repository instructions, test configuration, the changed production code, and nearby tests.
2. Identify the changed observable contract and its meaningful equivalence classes.
3. Run or inspect existing focused tests to establish current coverage and conventions.
4. Choose the boundary below and read the matching guide before writing or revising tests. Load only the guides for the levels you will change.
5. Add or revise only the cases needed to protect uncovered behavior.
6. Run the narrowest relevant tests while iterating. For a regression, reproduce the original failure when feasible and verify that it fails for the expected reason before applying the fix.
7. Run the repository-prescribed test and static-analysis gates before handoff.

Do not start a suite-wide audit or delete unrelated tests. Do not commit or push unless the user explicitly requests it.

## Choosing the Boundary

Use the cheapest level that can prove the contract. Choose by the defect the test must detect. For example, a query that selects the wrong rows belongs in a repository test even when the suite labels all database tests as integration tests.

- For calculations, transformations, and domain rules, read [Unit tests](references/unit-tests.md).
- For orchestration and business decisions across collaborators, read [Service tests](references/service-tests.md).
- For persistence queries, transactions, and database semantics, read [Repository tests](references/repository-tests.md).
- For validation, serialization, status, and public errors, read [API and contract tests](references/api-contract-tests.md).
- For components that must work together across a real boundary, read [Integration tests](references/integration-tests.md).

Keep a contract primarily at the layer that owns it. Add coverage at another layer only when that layer introduces a distinct failure mode.

## Writing the Test

The guides use illustrative pseudocode. Follow the project's test framework, naming conventions, and fixture patterns. Derive expected behavior from the actual contract.

1. Name the condition and expected outcome so a failing test identifies the broken rule.
2. Arrange the smallest valid starting state. Make the values that drive the decision visible. For a rejection, satisfy unrelated prerequisites so the test reaches the intended failure.
3. Exercise one behavior through its public entry point. Keep the action visible in the test. Use a sequence of actions when the sequence itself matters, such as replaying a request.
4. Compare the observable result with an independently derived expectation. Check that the fixture or a default response could not satisfy the assertion if the action were skipped.
5. Make each case runnable alone and in any order. Register cleanup for owned resources so it runs even after a failed assertion.

## Assertions

Assert exact observable outcomes: return values, errors, persisted state, emitted events, or contractual dependency interactions. Multiple assertions are appropriate when they describe one coherent outcome.

Avoid assertions that only prove execution, including:

- the result is non-null or a collection is nonempty when exact content matters
- a mock was called when its arguments or effect carry the contract
- the response is one of several outcomes
- the source contains a string or declaration
- an object has the same values supplied by the test

A valid internal refactor should not break the test unless the refactored mechanism is itself part of the contract.

## Cases and Parameterization

Partition inputs by semantic behavior. Use one representative per equivalence class plus true boundaries.

Each parameter row must exercise a distinct rule, branch, boundary class, or failure mode. Different values traversing the same logic do not justify additional rows. Prefer a small explicit test when parameterization obscures why cases differ.

Cover negative paths when they express meaningful product behavior, data semantics, or recovery policy. Do not enumerate impossible states without evidence that the system owns their handling.

## Dependencies and Fixtures

Keep the boundary under test real and isolated. Control unrelated sources of nondeterminism with fixed clocks, seeded inputs, or test doubles. Prefer real domain objects and internal collaborators when they remain fast and deterministic.

Assert calls, call counts, and ordering only when the interaction is contractual. Avoid mocks whose setup duplicates the implementation algorithm.

Keep fixtures local, minimal, and explicit about fields relevant to the behavior. Use shared builders when they remove irrelevant construction noise without hiding important state. Avoid sleeps, ambient time, uncontrolled randomness, calls to live external services, and order dependence.

## Do Not Create

- Tests of language, framework, compiler, type-checker, or schema-validator guarantees.
- Tests for trivial accessors, constant assignment, declarative mappings, or simple delegation without added behavior.
- Tests that inspect source layout, imports, annotations, filenames, or implementation structure when a standard static tool can enforce the rule.
- Tests of mocks, fixtures, factories, or test helpers unless those artifacts are shipped product functionality.
- Broad snapshots when focused semantic assertions are available.
- One test per production function as a mechanical completeness rule.
- New coverage solely to raise a percentage target.

## Revising Existing Tests

When an intentional product contract changes, update assertions to the new contract and preserve still-relevant regression coverage. When only implementation changes, repair tests that were coupled to internals rather than changing behavioral expectations.

Do not make a failing test pass by weakening it until it can no longer distinguish correct behavior. Confirm the production behavior before deciding that the test is wrong.

## Final Checks

For every added or materially revised test, confirm:

- it names and protects a distinct behavior or failure mode
- a plausible defect makes it fail
- existing tests do not already provide equivalent or stronger protection
- assertions target observable behavior with useful precision
- setup contains no irrelevant detail or excessive mocking
- parameter rows represent distinct semantics
- focused and required repository gates pass

Report the protected behaviors, tests changed, and exact verification commands.
