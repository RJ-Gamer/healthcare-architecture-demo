# Role-Based Access Control (RBAC)

Authorization is not a convenience check.
It is a **governance decision**.

This document explains how role-based access control (RBAC) is designed in this
architecture and why authorization is treated as an explicit, auditable concern
rather than a collection of conditional checks.


## Why Authorization Exists
Authorization exists to answer one question:
“Who is allowed to do this — and on what basis?”

In regulated systems, this question must be answered:
- Explicitly
- Consistently
- Defensibly

If the answer depends on hidden flags or implicit assumptions, the system is not compliant.

## What Authorization Is (and Is Not)
Authorization is:
- Explicit
- Role-driven
- Policy-enforced
- Reviewable

Authorization is NOT:
- `is_staff` checks
- Ad-hoc conditionals
- UI-level restrictions
- Assumed trust

UI restrictions can improve usability.
They do not provide authorization guarantees.

## Core RBAC Concepts
This architecture models authorization using three explicit concepts:

`Roles`
A role represents a responsibility within the system.

Examples:
- Administrator
- Practitioner
- Staff
- Patient

Roles describe who someone is allowed to be, not what they happen to be today.

## Permissions
A permission represents a specific, auditable capability.

Examples:
- `appointment.create`
- `appointment.approve`
- `record.update`
- `record.apply`

Permissions are:
- Named explicitly
- Fine-grained
- Stable over time

## Policies
A policy enforces whether a user with certain roles is allowed to perform a
specific action.

Policies connect:

```
User → Role → Permission → Action
```

This chain makes authorization decisions explainable under review.

## Role Assignment
Users are assigned roles explicitly.

Key properties:
- Users may have multiple roles
- Roles can be added or removed
- Role history can be audited

There are no implicit roles derived from:
- User attributes
- Account age
- Environment
- Hardcoded assumptions

## Service-Layer Enforcement
All authorization checks are enforced in service-layer functions.

This guarantees:
- Consistent enforcement across all entry points
- No bypass via background jobs or scripts
- Centralized reasoning about permissions

Models and views do not decide authorization.

## Authorization Failures
When authorization fails, the system fails explicitly.

There is:
- No silent fallback
- No partial success
- No “best effort” behavior

A failed authorization is treated as a governance violation, not a UX problem.

## Relationship to Auditability
Authorization decisions are security controls.
Audit records are evidence of their application.

While not every permission check generates an audit event:
- Every authorized action does
- Every approval decision does

This ensures auditors can see not just what happened, but that it was allowed to happen.

## Why This Matters in Healthcare Systems
Healthcare systems often fail audits not because access was abused,
but because access rules were undocumented or implicit.

Auditors ask:
- Why could this user perform this action?
- What role granted that capability?
- When was that role assigned?

RBAC modeled this way answers those questions directly.

## Design Tradeoffs
This approach prioritizes:
- Explicitness over convenience
- Governance over speed
- Defensibility over flexibility

It intentionally avoids:
- Role inference
- Permission inheritance chains
- “Superuser” shortcuts

Complexity is handled by clarity, not magic.

## Closing Thought
If an authorization rule cannot be explained in one sentence,
it does not belong in a regulated system.