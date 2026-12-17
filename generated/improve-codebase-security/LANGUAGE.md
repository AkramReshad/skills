# Security Language

## Security invariant

A security invariant names an asset, the conditions in scope and an observable guarantee. State it so two reviewers can agree whether it holds. For example, a report job must stay within its configured memory budget even when every requested operation is authorized.

**Confidentiality** concerns who learns information. **Integrity** concerns which data, decisions and effects remain trustworthy. **Availability** concerns continued service within defined operating limits. Also consider identity, origin, accountability and recovery where the domain depends on them.

## Trust and ownership

A **trust boundary** marks a change in assumptions about identity, data, code, resources or configuration. A **control** may live in application logic, configuration, build tooling or infrastructure. The **owner** is the component responsible for the guarantee. Account for controls supplied by other layers.

**Authority** defines which actions an actor may perform on a resource in a given context. For delegated work, distinguish the initiating actor from the service carrying out the task. Record the scope and lifetime of the grant when relevant.

## Invariant walkthrough

Connect the asset, invariant, supporting evidence, adverse condition, control and observable result. Establish the expected guarantee independently of the current implementation. Cite contracts, accepted standards, operational limits or corroborating domain evidence. Make inferred assumptions explicit.

## Paired evidence

The **adverse case** exercises the condition under which the guarantee matters. The **preservation case** demonstrates continued useful behaviour. Both can be assertions on one artifact, such as a required audit event that contains an operation identifier and omits private fields.

An **observable result** may be a state transition, field set, resource count, verified artifact property or effective configuration. Match the evidence to the claim. A configuration check can establish a configured limit. Runtime enforcement requires behavioural evidence.
