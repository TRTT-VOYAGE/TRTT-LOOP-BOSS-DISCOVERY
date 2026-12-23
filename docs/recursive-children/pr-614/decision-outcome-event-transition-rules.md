# Decision Outcome Event Transition Rules

**Parent PR:** #614
**Parent merge commit:** `2b2e1b5cd9dfa47c7d9400f4a60f0a9f41099714`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify how decision outcome events relate over time without rewriting prior events. This document defines a conceptual event model; it does not implement a state machine.

## Event envelope
Each event SHOULD include:
- `decision_id`: stable identifier for the decision.
- `event_id`: globally unique event identifier.
- `event_type`: PROPOSED, DECIDED, DEFERRED, REVOKED, SUPERSEDED, or CORRECTED.
- `recorded_at`: timestamp when the event was recorded.
- `effective_at`: timestamp when the disposition takes effect, if applicable.
- `authority_reference`: evidence of the decision-maker and decision scope.
- `supersedes_event_id`: prior event being corrected or superseded, where applicable.
- `reason`: concise explanation of the transition.
- `evidence_refs`: stable evidence identifiers supporting the event.

## Transition invariants
1. A decision begins as PROPOSED or is explicitly imported with its source history.
2. DECIDED records an explicit disposition and its scope.
3. DEFERRED records that no final disposition has been made; it is not approval.
4. REVOKED withdraws a prior disposition from its effective time and must identify the event affected.
5. SUPERSEDED links a newer decision or event that replaces the earlier disposition.
6. CORRECTED adds a correction event; it never edits the earlier event.
7. Events with missing or ambiguous authority evidence are NOT VERIFIED and cannot be treated as an authorization grant.

## Ordering and duplicate handling
- Use recorded_at for audit chronology and effective_at for business applicability.
- Preserve both when they differ.
- Duplicate event identifiers are invalid.
- Replayed submissions should be recognized by stable event identity and not create conflicting dispositions.
- Out-of-order arrivals remain recorded but require reconciliation before a current state is asserted.

## Acceptance criteria
1. Every correction or supersession points to the exact earlier event.
2. No transition deletes or rewrites history.
3. Deferred and proposed states are never interpreted as approval.
4. Conflicting or out-of-order events remain visible pending reconciliation.
5. State reconstruction is labelled NOT TESTED until implemented and exercised.

## Verification boundary
Documentation-only specification. State-machine implementation, idempotency, ordering and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**