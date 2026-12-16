# Security Language

Use the repository's names for actors, resources, operations and data classes.

- **Policy source** means an authoritative requirement, such as an approved access matrix, privacy rule or explicit contract test. Cite the exact rule. Implementation alone cannot establish its own correctness.
- **Control owner** is the component responsible for maintaining the guarantee. Its **enforcement point** applies the decision before the protected effect.
- **Protected effect** is the observable outcome governed by the rule, such as a state change, a queued job or the fields written to a log.
- **Restricted case** exercises the required limit. A successful response with selected fields withheld can be the correct result.
- **Permitted case** proves the supported operation still delivers its intended effect. Keep other conditions equal where possible.
- **Control gap** requires evidence that the implementation disagrees with the rule. **Coverage gap** requires evidence that the current tests omit a meaningful assertion. Keep their impact claims separate.
