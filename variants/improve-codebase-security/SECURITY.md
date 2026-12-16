# Security

Use the [authority test](LANGUAGE.md) for each representative operation. Work from repository contracts, existing controls and isolated tests with synthetic data. Keep sensitive values out of evidence. Exclude live probing and real credentials.

## Boundary walkthrough

1. State the actor, action, resource and context in domain terms. Identify the intended recipient of any information or work.
2. Establish the authority limit. Cite an explicit rule when available. Otherwise use corroborating domain evidence such as an ownership contract and tests for the same operation. Explain the inference. A dedicated policy document is optional.
3. Trace the decision through the responsible components to the observable effect. Account for shared controls and inherited configuration. Identify whose authority applies at each transition.
4. Compare the expected and observed effects. Record which legitimate outcome must remain possible and how to verify both outcomes at the same interface.

## Classify the gap

| Effect | Test | Evidence to record |
| --- | --- | --- |
| Read | Audience | Recipient, permitted fields and actual projection |
| Change | Scope | Authorized resource and resulting state |
| Initiate work | Delegation | Granted operation and work accepted on the actor's behalf |
| Continue work | Lifetime | When the grant must hold and when the decision takes effect |

Use the effect test across all categories. A response status alone says little about committed state, delivered data or queued work.

## Decide

- **Accept** a concrete excess effect with a supported authority limit, a bounded correction and a way to verify both outcomes. Rank by impact and affected scope.
- **Reject** when existing enforcement already guarantees the limit or the concern is speculative. A missing test alone belongs to coverage.
- **Defer** when evidence conflicts, a product decision is required or isolated verification is unavailable. Record the missing fact.

Keep the correction with the component that owns the decision. Preserve established grants and required audit behaviour. Escalate changes to the permission model or domain ownership separately.

## Verification

Use the same supported interface and synthetic resource before and after the change. Vary the relevant authority condition while keeping unrelated inputs fixed. Exercise the actual decision and observe its effects. Substitute only external dependencies at existing seams.

The restricted assertion must fail on the baseline for the identified reason and pass after correction. The permitted assertion must pass on both versions. A setup failure or a blanket denial proves neither. Check all affected entry points named in the candidate.

For example, a published directory entry may expose a display name to members and contact details to its owner. Verify the member view contains the name and omits the private field. Verify the owner view still includes the synthetic contact details. Removing the whole entry would fail the member assertion.
