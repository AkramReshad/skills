# Security Design

Use this process when the user requests alternatives. Work locally unless the user explicitly authorizes parallel agents.

## 1. Frame the invariant

Present the [invariant walkthrough](SECURITY.md) with the asset, required guarantee, relevant adverse condition, supporting tests, control owner and observed consequence. Define the [observable result](LANGUAGE.md) that would establish the guarantee.

## 2. Produce alternatives

Use the same brief for each approach, including paths, affected callers, dependencies and existing controls. Explore three approaches locally or give each authorized agent one approach.

1. Correct the existing control in its owning component.
2. Represent the guarantee in a shared domain operation, configuration or build rule that already owns the decision.
3. Remove a risky assumption by narrowing the data, capabilities or resource budget the component needs.

For each viable design, show the resulting walkthrough, ownership, failure behaviour, affected interfaces and verification method. Identify any change requiring a new policy or operational decision.

## 3. Compare and recommend

Compare designs under the same adverse condition. Weigh residual assumptions, compatibility, operational cost and maintainability. Recommend the simplest design that upholds the invariant and preserves legitimate behaviour.
