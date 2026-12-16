# Security Design

Use this process when the user asks for alternative designs for a selected security candidate. Work locally unless the user explicitly authorizes parallel agents.

## 1. Frame the decision

Show the [boundary walkthrough](SECURITY.md) in the project's vocabulary. Name the actor, grant, resource, effect, responsible component and [invariants](LANGUAGE.md). State the restricted and permitted outcomes every design must satisfy.

## 2. Produce alternatives

Use the same brief for each design, including file paths, callers, authority evidence, current effect and verification cases. Explore three distinct approaches locally or give each authorized agent one approach.

1. Correct the decision at the existing enforcement point with the smallest change.
2. Express the limit through a shared domain operation that already owns the decision.
3. Narrow the data or delegated capability supplied to the component performing the effect.

Discard designs that require changing the grant or violate domain ownership. Explain any constraint that rules out an approach.

For each viable design, show the resulting walkthrough, the affected interfaces and callers, where authority is established, how both effects are checked, and what happens when authority cannot be established.

## 3. Compare and recommend

Compare the designs on the same restricted and permitted cases, consistency across callers, ownership, maintenance cost and compatibility. Recommend the simplest design that meets every invariant and explain why.
