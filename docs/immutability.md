# Immutability

In regulated systems, data is not “updated”.
It is **superseded**.

This document explains how immutability is treated as a foundational design
principle in this architecture and why regulated data is never overwritten.


---

## Why Immutability Exists

```md
Immutability exists to preserve truth over time.
```

In healthcare systems, historical data must remain:

* Intact
* Verifiable
* Defensible

Audits rarely ask:

> “What is the current value?”

They ask:

* What was the value before?
* When did it change?
* Who authorized the change?
* What evidence supports that decision?

Mutable data erases the answers to those questions.

---

## What Immutability Is (and Is Not)

```md
Immutability is:
- Append-only
- Versioned
- Explicitly linked to history

Immutability is NOT:
- Soft deletes
- Overwriting rows
- Update-in-place with logs
- Relying on backups for history
```

Backups protect against loss.
They do **not** provide historical intent.

---

## Versioned Records

```md
All regulated domain records are modeled as versioned entities.
```

Each version:

* Represents a point-in-time truth
* Is immutable once created
* References the version it supersedes

This creates a clear, navigable history rather than a flattened timeline.

---

## Supersession, Not Modification

```md
Changes do not modify existing records.
They create new records that supersede previous versions.
```

This ensures:

* Original data remains untouched
* Corrections do not erase mistakes
* Historical context is preserved

A system that overwrites data is a system that rewrites history.

---

## Approval-Before-Effect

```md
All immutable record changes require approval before taking effect.
```

This enforces:

* Separation of intent and effect
* Oversight before mutation
* Traceable decision-making

No data version exists without:

* A recorded request
* A recorded decision
* A recorded actor

---

## Relationship to Auditability

```md
Immutability and auditability reinforce each other.
```

* Immutability preserves *what* existed
* Audit logs preserve *why* it changed

Together they allow:

* Full historical reconstruction
* Non-repudiation of actions
* Defensible explanations under review

---

## Why This Matters in Healthcare Systems

```md
Healthcare systems are often judged years after decisions are made.
```

At that point:

* Developers are gone
* Context is lost
* Memory is unreliable

Immutable records ensure the system itself carries the evidence.

---

## Design Tradeoffs

```md
This approach prioritizes:
- Historical integrity over convenience
- Evidence over performance shortcuts
- Correctness over ease of updates
```

It intentionally avoids:

* In-place updates
* “Fixing” records silently
* Collapsing history for simplicity

Immutability accepts storage cost in exchange for trust.

---

## Common Objections (and Why They Fail)

```md
“Storage is expensive.”
→ Loss of trust is more expensive.

“Logs are enough.”
→ Logs explain execution, not data truth.

“We can infer history.”
→ Inference is not evidence.
```

---

## Closing Thought

```md
If data can be silently changed, it cannot be trusted —
regardless of how secure the system appears.
```
