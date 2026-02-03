# End-to-End Examples

This document demonstrates how the core architectural primitives work together
in real workflows.

The examples are intentionally minimal and backend-focused. They exist to show
**decision flow, traceability, and evidence**, not UI behavior.

---

## Example 1 — Appointment Booking (Primary)

This example demonstrates how a common healthcare workflow is handled when
auditability, approvals, authorization, and observability are designed in from
the beginning.

---

### Step 1 — Appointment Requested (Intent)

A patient requests an appointment.

What happens:

* Authorization is checked (`appointment.create`)
* An appointment is created in a **PENDING** state
* An approval request is recorded
* An audit event is emitted
* A domain event is emitted with a correlation ID

What does **not** happen:

* No appointment is confirmed
* No silent state transition occurs

At this point, the system has recorded **intent**, not effect.

---

### Step 2 — Approval Pending (Governance)

The approval request exists independently of the appointment.

Key properties:

* The request identifies the target appointment
* The requested action is explicit
* No domain state has changed

This allows:

* Review without side effects
* Safe delays
* Clear accountability

---

### Step 3 — Appointment Approved (Decision)

An authorized administrator approves the request.

What happens:

* The approval decision is recorded immutably
* The appointment state transitions to **APPROVED**
* An audit event records the decision
* A correlated domain event is emitted

What is preserved:

* Who approved the appointment
* When it was approved
* Why it was approved (if provided)

No part of this decision overwrites history.

---

### Step 4 — Evidence Trail

After the workflow completes, the system can answer:

* Who requested the appointment?
* Who approved it?
* What state transitions occurred?
* In what order did events happen?
* Which actions were part of the same operation?

These answers come from system records alone — not inference.

---

## Example 2 — Medical Record Update (Secondary)

This example demonstrates immutable data handling with approval-before-effect.

---

### Step 1 — Update Requested (Intent)

A practitioner proposes an update to a patient record.

What happens:

* Authorization is checked (`record.update`)
* An approval request is created
* An audit event records the proposed change
* No data is modified

The existing medical record remains untouched.

---

### Step 2 — Approval Decision (Governance)

An authorized actor reviews the request.

What happens:

* The approval decision is recorded immutably
* No existing data is altered

The system now has a **decision**, but still no mutation.

---

### Step 3 — New Record Version Created (Effect)

After approval:

* A new medical record version is created
* The new version references the prior version
* The original record remains unchanged
* An audit event records the update
* A domain event is emitted

The system now reflects the change **without erasing history**.

---

### Step 4 — Historical Integrity

At any point, the system can show:

* All versions of the record
* When each version was created
* Who authorized each change
* What data existed at each point in time

No backups or log reconstruction are required.

---

## Cross-Cutting Observations

Across both examples, several properties hold true:

* **Intent is always recorded before effect**
* **Decisions are immutable**
* **Authorization is explicit**
* **Audit logs provide evidence**
* **Correlation IDs provide narrative**

These properties are architectural guarantees, not conventions.

---

## Why These Examples Matter

These workflows demonstrate that compliance is not an add-on.

It is the result of:

* Explicit modeling
* Service-layer enforcement
* Immutable history
* Traceable behavior

The same primitives apply to:

* Cancellations
* Corrections
* Administrative overrides
* Future healthcare workflows

---

## Closing Thought

```md
If a system can explain how it reached its current state without ambiguity,
it is prepared for scrutiny — not just operation.
```
