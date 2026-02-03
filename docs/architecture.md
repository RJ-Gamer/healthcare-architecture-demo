# Architecture Overview

This project is intentionally designed around *compliance primitives* rather than
features.

Instead of starting from user-facing functionality (CRUD, views, APIs), the system
is structured to make auditability, approvals, authorization, immutability, and
traceability first-class architectural concerns.

## Core Idea: Compliance Primitives vs Domain Behavior

The system is divided into two conceptual layers:

1. **Core**
   Cross-cutting compliance primitives that enforce *how* the system is allowed to
   behave.

2. **Domains**
   Business-specific behavior that describes *what* the system does.

## Core Layer Responsibilities

The `core/` layer contains reusable primitives that apply across all domains.

## Auditability (`core/audit`)

Provides an append-only audit log that records:
- Who performed an action
- What action occurred
- Which domain object was affected
- When it occurred
- How it relates to other actions (correlation ID)

Audit records are immutable by design and cannot be modified or deleted.

## Approvals (`core/approvals`)

Models approval as an explicit decision workflow rather than a boolean field.

Key properties:
- Intent is recorded before effect
- Decisions are immutable
- State transitions are explicit
- Approval history is preserved

This avoids silent or untraceable changes in regulated workflows.

## Authorization (`core/authz`)

Implements role-based access control (RBAC) using explicit roles, permissions, and
policy checks.

Authorization is enforced in the service layer, not in views or models, ensuring
that all entry points follow the same rules.

## Immutability (`core/immutability`)

Provides patterns for handling regulated data as immutable records.

Rather than modifying existing rows, changes create new versions that preserve
historical state and intent.


## Observability (`core/observability`)

Defines a domain-event layer with correlation IDs that allow system behavior to be
reconstructed across multiple actions.

Observability is treated as a narrative tool, not a metrics dashboard.

## Security Defaults (`core/security`)

Centralizes service-layer guards and defensive defaults to prevent unsafe mutations,
implicit trust, or direct model access.


## Domain Layer Responsibilities

The `domains/` layer contains business behavior expressed in terms of the core
primitives.

## Appointments (`domains/appointments`)

Serves as the primary end-to-end example.

Demonstrates:
- Approval-required state transitions
- Role-based authorization
- Audit logging of all changes
- Correlation-aware observability

## Records (`domains/records`)

Serves as a secondary example focused on immutability.

Demonstrates:
- Approval-before-effect updates
- Versioned data models
- Preservation of historical records

## Service-Layer Enforcement

All state changes occur through explicit service functions.

Models are intentionally kept simple and do not:
- Enforce permissions
- Emit audit events
- Perform approval logic

This prevents logic from being scattered across the codebase and ensures consistent
compliance enforcement.

## Dependency Rules (Strict)

Allowed dependencies:
- Domains → Core
- Core → Django

Forbidden dependencies:
- Core → Domains
- Domain → Domain
- Views → Models (for mutations)

 
## Why This Architecture Exists

In regulated systems, the cost of retrofitting compliance is significantly higher
than designing for it upfront.

This architecture prioritizes:
- Explicit decisions over implicit behavior
- Historical evidence over convenience
- Explainability over cleverness

## What This Architecture Optimizes For

This system is optimized for:
- Audit readiness
- Change traceability
- Reasoning under scrutiny
- Long-term correctness

## Closing Thought

This architecture exists to guide engineers through building systems that must be
explained, defended, and trusted — not just shipped.
