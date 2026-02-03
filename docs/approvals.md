# Approval Workflows

In regulated systems, approvals are not a feature.
They are a **governance mechanism**.

This document explains how approvals are modeled in this architecture and why
they are treated as first-class, auditable decisions rather than boolean flags.


## Why Approvals Exist

Approvals exist to separate **intent** from **effect**.

A user may request that something happen, but the system must explicitly decide
whether that request is allowed to take effect.


## What an Approval Is (and Is Not)

An approval is:
- An explicit request
- A recorded decision
- A historical artifact

An approval is NOT:
- A boolean field
- A temporary status flag
- An implicit side effect


## Approval Lifecycle

Each approval follows a simple, explicit lifecycle:

PENDING → APPROVED | REJECTED

Key properties:

- Only pending approvals can be decided
- Decisions are final
- State transitions are explicit and validated

There is no “undo” and no silent overwrite.


## Approval Request
An ApprovalRequest represents **intent**.

It records:
- Who requested the action
- What action is being requested
- Which domain object is affected
- When the request was made


Importantly:
- Creating an approval request does not change system state
- It only records the request for later evaluation

This prevents premature or accidental mutations.

## Approval Decision

An ApprovalDecision represents **judgment**.

It records:
- Who made the decision
- What the decision was
- When it was made
- Why it was made (optional reason)

Decisions are immutable.

Once recorded, they cannot be edited or deleted.
This ensures the decision history remains trustworthy.


## Separation of Intent and Effect

Approval workflows enforce a strict separation:

1. Intent is recorded (ApprovalRequest)
2. Decision is made (ApprovalDecision)
3. Effect is applied (domain mutation)

No domain state is changed before approval.

This pattern ensures:
- Clear accountability
- Predictable behavior
- Safe rollback at the decision stage


## Service-Layer Enforcement

All approval logic is enforced in service functions.

Domain models:
- Do not decide approvals
- Do not mutate state based on approval
- Do not contain permission logic


This guarantees:
- Consistent enforcement
- Centralized control
- Audit-friendly reasoning

## Audit Integration

Every approval decision emits an audit event.

Audit records capture:
- The decision
- The actor
- The affected object
- The reasoning (if provided)

## Why This Matters in Healthcare Systems

Healthcare audits rarely ask:
“Was this field set correctly?”

They ask:
- Who requested this change?
- Who approved it?
- When did it take effect?
- What evidence supports the decision?


## Design Tradeoffs

This approach prioritizes:
- Explicitness over convenience
- History over simplicity
- Governance over speed


## Closing Thought

Approvals are not a workflow optimization.
They are a commitment to accountability.
