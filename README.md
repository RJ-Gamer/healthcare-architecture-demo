# Django for Healthcare: Audit-Ready, Approval-Driven Architecture

Most healthcare Django applications fail compliance not because of security bugs,
but because audit logs, approval workflows, access control, and traceability were
never designed into the system.

This repository is a **compliance-first Django reference architecture** that shows
how to build healthcare systems where decisions are explicit, actions are auditable,
and data is immutable by default.

## 🔒 Full Reference Implementation

This repository contains public documentation and structural examples.

The complete reference implementation — including full service logic,
enforcement, and compliance primitives — is available here:

👉 Get the full version on Gumroad: <LINK>git 


## What This Is

This project is a **reference architecture**, not a boilerplate or SaaS starter.

It demonstrates how to design healthcare applications using Django with:
- Append-only audit logging
- Approval-before-effect workflows
- Explicit role-based access control (RBAC)
- Immutable domain records
- Correlation-aware observability

## What This Is NOT

This project does NOT:
- Claim legal, HIPAA, or regulatory certification
- Replace professional compliance or legal advice
- Provide a plug-and-play production application

## Core Design Principles

This architecture is built on a few non-negotiable principles:

1. **Auditability over convenience**
   Every compliance-relevant action produces immutable evidence.

2. **Approvals are state machines, not boolean flags**
   Decisions are recorded, not overwritten.

3. **Authorization is explicit**
   No implicit permissions or `is_staff` shortcuts.

4. **Regulated data is immutable**
   Changes create new versions instead of modifying history.

5. **Observability explains behavior**
   Correlation IDs make system behavior reconstructible.

## Project Structure

The repository is organized around *compliance primitives* and *domain behavior*:

core/
- audit/          → append-only audit events
- approvals/      → approval workflows and decision history
- authz/          → roles, permissions, and policy enforcement
- immutability/   → patterns for immutable data
- observability/  → domain events and correlation IDs
- security/       → service-layer guards and defaults

domains/
- appointments/   → primary example (appointment booking)
- records/        → secondary example (immutable record updates)

## End-to-End Examples

This repository includes two concrete examples:

### Appointment Booking (Primary)
Demonstrates:
- RBAC enforcement
- Approval-required state transitions
- Audit logging for every action
- Correlation-aware observability

### Medical Record Updates (Secondary)
Demonstrates:
- Immutable data handling
- Approval-before-effect updates
- Full historical traceability

## How to Read This Repository

Recommended reading order:

1. docs/architecture.md
2. docs/auditability.md
3. docs/approvals.md
4. docs/rbac.md
5. docs/immutability.md
6. docs/observability.md
7. docs/examples.md


## Supported Versions

- Python 3.12 (recommended)
- Django 5.0+

This is a reference architecture. The patterns apply to earlier Django versions,
though minor adjustments may be required.

## LICENSE

This project is released under a commercial license.
See LICENSE for details.
