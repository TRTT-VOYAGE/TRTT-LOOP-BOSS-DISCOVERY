# Delegation Handoff Acceptance and Rejection Log

**Parent PR:** #690  
**Parent merge commit:** `4684c7569ed43c836ef35beef11917dcbf668702`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Handoff outcome fields
handoff_id, delegation_id, requested_scope, receiving_role, received_at, outcome, rationale, exclusions, unresolved_conditions, decision_reference and superseding_handoff.

## Outcomes
ACCEPTED, ACCEPTED_WITH_LIMITS, DECLINED, RETURNED_FOR_CLARIFICATION and EXPIRED.

## Rules
- Acceptance confirms receipt of bounded responsibility, not automatic permission beyond the delegation.
- Declines and expirations remain in the audit history.
- Any scope change requires a new decision record.
- Silence is not acceptance.

## Acceptance
The log makes receipt, scope, limitations and disposition independently auditable.

## Verification boundary
Documentation-only log schema. No live handoff was issued or accepted.
