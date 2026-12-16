# Security Control Design

For a selected candidate, state the policy source, owner, affected callers and paired cases from [SECURITY.md](SECURITY.md). Keep policy fixed across alternatives.

For a control gap, compare correcting the existing enforcement point, reusing a shared repository control, and expressing the rule in an existing declarative policy layer where applicable. For each viable design, identify where the decision happens, what effects it governs, who owns it, how failures behave and which callers change.

For a coverage gap, compare a focused control test with a boundary test through a supported caller. Choose the narrowest layer that observes the required effect and exercises the actual control.

Recommend the simplest design that satisfies both cases and preserves existing protections. Include the baseline evidence, expected final outcomes and isolated verification method. Leave unresolved policy decisions with the policy owner.
