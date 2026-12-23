# Reopening Criteria and Follow-up Ownership Register

**Parent PR:** #692  
**Parent merge commit:** `3cd2a8cfefe163c47035bbcd5df3bbd5bb156ff6`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Reopening triggers
- material new evidence;
- integrity or provenance challenge;
- newly identified affected consumer;
- decision-authority defect;
- failed or incomplete verification;
- unresolved risk crossing an approved threshold.

## Follow-up fields
followup_id, escalation_id, trigger, owner_role, due_condition, status, evidence_reference, last_reviewed_at and closure_reference.

## Rules
- Reopening appends a new event and preserves the prior closure.
- A follow-up without an accountable owner remains UNASSIGNED.
- Overdue or blocked items remain visible.
- Closing a follow-up does not rewrite the original decision.

## Acceptance
Reopening and follow-up history are traceable, and unresolved items cannot disappear from the record.

## Verification boundary
Documentation-only register. No real escalation was reopened or assigned.
