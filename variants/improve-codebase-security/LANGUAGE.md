# Security Language

## Actor and authority

An **actor** is the principal whose permission matters for a particular action. A user can request work that a service carries out. Record both identities and the scope delegated to the service. An autonomous maintenance job may have its own authority.

**Authority** binds an actor to an action on a resource under specific conditions. A workspace editor may update a draft in that workspace. Publishing the draft is a separate action. Ownership, audience, tenant, grant lifetime and operation can each change the answer.

## Boundary and effect

A **trust boundary** is a transition where identity, authority or audience changes. It can occur inside a process, for example when a private record becomes a public view.

A **protected effect** is what a recipient learns, what state changes or what work begins. Include secondary effects such as a notification or a queued action when the contract governs them.

An **enforcement point** is the component that constrains an effect. A repository scope, a projection or a delegated permission can enforce a rule. A caller may rely on a guarantee provided elsewhere.

## Evidence

An **authority gap** requires a supported limit and evidence of an effect beyond it. A **boundary walkthrough** records the actor, action, resource, context, decision owner and resulting effect. Cite the evidence for the intended limit separately from the evidence for current behaviour.

An **invariant** is a guarantee to preserve, including legitimate access, required audit events, existing isolation and domain ownership.

## Tests

- **Authority test** — Can an actor read data, change state or initiate work beyond their authority?
- **Scope test** — Does the decision cover this actor, action and resource in this context?
- **Audience test** — Does each recipient receive only the information intended for that audience?
- **Delegation test** — Does work performed on behalf of an actor stay within the authority granted for the task?
- **Lifetime test** — Is the grant valid at the point the contract requires it?
- **Effect test** — Do the observable results agree with the decision?
- **Preservation test** — Does the corresponding permitted operation still produce its required result?
