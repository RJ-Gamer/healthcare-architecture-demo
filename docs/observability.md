# Observability

Observability is not about metrics dashboards.
It is about the ability to **reconstruct system behavior** after the fact.

This document explains how observability is designed in this architecture to
support auditability, traceability, and operational reasoning in regulated systems.

---

## Why Observability Exists

```md
In regulated systems, observability exists to answer questions that arise
after decisions have already been made.
```

Typical questions include:

* What sequence of actions led to this outcome?
* Which events were part of the same logical operation?
* Were any steps skipped or repeated?
* Can this behavior be explained without external context?

Observability exists to answer these questions **from system records alone**.

---

## Observability vs Monitoring

```md
Monitoring tells you that something is wrong.
Observability tells you *why* it happened.
```

This architecture prioritizes observability over:

* Alerting
* Dashboards
* Performance graphs

Those can be layered on later.

---

## Domain Events

```md
System behavior is expressed using explicit domain events.
```

Domain events:

* Represent meaningful actions (not low-level logs)
* Are immutable once emitted
* Carry contextual payloads
* Are associated with correlation identifiers

They describe *what the system did*, not *how it executed*.

---

## Correlation IDs

```md
Correlation IDs group multiple actions into a single logical operation.
```

A correlation ID:

* Is created at the start of a logical workflow
* Is passed through approvals, audits, and domain changes
* Allows events to be viewed as a coherent narrative

This is essential when:

* Operations span multiple services
* Approvals delay effects
* State transitions are asynchronous or distributed

---

## Event Emission

```md
All domain events are emitted through a single, explicit emitter.
```

This ensures:

* Consistent event structure
* Centralized control
* Easy future integration with tracing systems

Domain logic does not depend on any observability vendor or transport.

---

## Relationship to Auditability

```md
Audit logs provide evidence.
Observability provides narrative.
```

* Audit logs answer: *What happened?*
* Observability answers: *How did it unfold?*

Together they allow:

* Timeline reconstruction
* Cause-and-effect analysis
* Confident post-incident reviews

---

## Observability in Practice

```md
A single user action often produces multiple events.
```

For example:

* Appointment requested
* Approval created
* Approval decided
* Appointment approved

With correlation IDs, these events form a single traceable chain rather than isolated facts.

---

## Why This Matters in Healthcare Systems

```md
Healthcare systems are reviewed under pressure.
```

During:

* Audits
* Incidents
* Legal inquiries

At those moments:

* Memory is unreliable
* Assumptions are challenged
* Only recorded behavior matters

Observability ensures the system can speak for itself.

---

## Design Tradeoffs

```md
This approach prioritizes:
- Explainability over verbosity
- Semantic events over raw logs
- Traceability over convenience
```

It intentionally avoids:

* Log-based reconstruction
* Implicit event inference
* Vendor-specific instrumentation

---

## Closing Thought

```md
If system behavior cannot be reconstructed after the fact,
it cannot be trusted — regardless of uptime or performance.
```
