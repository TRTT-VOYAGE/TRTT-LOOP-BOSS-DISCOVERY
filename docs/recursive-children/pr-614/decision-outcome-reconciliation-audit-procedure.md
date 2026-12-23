# Decision Outcome Reconciliation and Audit Procedure

**Parent PR:** #614
**Parent merge commit:** `2b2e1b5cd9dfa47c7d9400f4a60f0a9f41099714`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define a repeatable review procedure for reconstructing the recorded outcome of a decision from append-only events and linked evidence.

## Reconciliation procedure
1. Identify the decision_id and collect all events linked to it.
2. Validate that each event_id is unique and each referenced predecessor exists.
3. Order events by recorded_at while retaining effective_at as a separate field.
4. Resolve correction and supersession links without removing the events they reference.
5. Check that each DECIDED, REVOKED, or SUPERSEDED event has an authority_reference.
6. Resolve every evidence_refs identifier to an evidence record or label it missing.
7. Identify contradictory, duplicated, out-of-order, or orphaned events.
8. Produce a current-state conclusion only when the event chain and authority evidence are sufficiently complete.
9. Record unresolved items and the reason no definitive conclusion can be made.

## Audit output fields
- `decision_id`
- `reconciliation_id`
- `reviewed_at`
- `event_ids_reviewed`
- `current_disposition`
- `authority_status`
- `evidence_completeness`
- `conflicts`
- `missing_references`
- `review_status`
- `limitations`

## Review status
Use PASS only when the event chain is internally consistent and all required authority/evidence references are available for the stated scope. Use NOT VERIFIED for incomplete evidence, BLOCKED for access/dependency barriers, and FAIL for invalid identifiers or broken required links. NOT TESTED remains appropriate when no reconciliation test has been executed.

## Acceptance criteria
1. The procedure can identify missing, duplicate, orphaned, and conflicting events.
2. Original events remain intact after reconciliation.
3. The audit output distinguishes current disposition from unresolved history.
4. A reconstructed disposition never exceeds the scope of its authority evidence.
5. Every report states the review timestamp and limitations.

## Verification boundary
Documentation-only procedure. Automated reconciliation, audit reporting and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**