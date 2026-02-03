# Auditability

Auditability is not logging.
Auditability is the ability to **reconstruct what happened, why it happened, and who was responsible** — without relying on memory, assumptions, or external context.

This document explains how auditability is treated as a first-class architectural concern in this system.


## Why Auditability Exists

In regulated systems, auditability exists to answer questions after the fact.

Not hypothetical questions.
Not debugging questions.
But accountability questions.


Typical audit questions include:

- Who initiated this action?
- Who approved it?
- What changed as a result?
- When did each step occur?
- Can this sequence be proven from system records alone?

Auditability exists to answer these without interpretation.

## What Auditability Is (and Is Not)

Auditability is:
- Append-only
- Actor-centric
- Time-ordered
- Correlation-aware

Auditability is NOT:
- Debug logging
- Error tracking
- Analytics events
- Mutable history

## Append-Only Audit Events

All audit records in this system are append-only.

Once written:
- They cannot be edited
- They cannot be deleted
- They cannot be reordered

This guarantees:
- Historical integrity
- Non-repudiation
- Trustworthiness under scrutiny

Any system that allows audit records to be modified is not auditable.

## Actor-Centric Design

Every audit event records an explicit actor.

An actor may be:
- A human user
- A system process
- An automated workflow

If an action cannot be attributed to an actor, it is considered non-compliant.

This eliminates ambiguity such as:
- “The system did it”
- “It happened automatically”
- “We’re not sure who triggered this”


## Action Semantics

Audit events record intent, not just outcome.

Each event includes:
- A logical action identifier (e.g. `creappointment.approved`)
- The affected domain object
- Optional contextual metadata

This ensures audit records express meaning, not just data mutations.

## Target Explicitness

Every audit event identifies the affected object explicitly.

This includes:
- Domain type
- Domain identifier

This prevents:
- Ambiguous joins
- Guesswork during reviews
- Reconstructed narratives based on inference

An audit trail should never require a debugger to interpret.

## Correlation IDs

Audit events include correlation identifiers that link multiple actions into a
single logical operation.

Correlation IDs allow auditors and engineers to see:
- Which events belong together
- How intent flowed into effect
- Whether intermediate steps were skipped

This is essential when:
- Approvals span multiple actions
- State transitions occur over time
- Side effects are distributed

## Service-Layer Enforcement

Audit events are emitted exclusively from service-layer functions.

This guarantees:
- All state-changing operations are auditable
- No audit logic is bypassed accidentally
- Domain models remain free of side effects

Direct model mutations without audit emission are treated as architectural violations.


## Relationship to Approvals

Auditability and approvals are complementary.

- Approvals record decisions
- Audit logs record evidence

Together they create a traceable chain:

`Intent → Decision → Effect → Evidence`

This chain is what auditors actually validate.

## Why This Matters in Healthcare Systems

Healthcare audits rarely focus on technical correctness. They focus on accountability.

Auditors ask:
- Can this change be explained?
- Can it be defended?
- Can it be proven?

A system without strong auditability forces teams to:
- Rely on oral explanations
- Reconstruct timelines manually
- Defend assumptions instead of evidence

This architecture avoids that entirely.

## Design Tradeoffs
This approach prioritizes:
- Historical accuracy over convenience
- Evidence over performance shortcuts
- Explainability over minimal storage


It intentionally avoids:
- Mutable audit tables
- Implicit or inferred actors

Overloading logs as audit records

## Closing Thought

If a system cannot explain itself after the fact, it is not compliant — regardless
of how secure or well-tested it appears.