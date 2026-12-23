# Evidence Retention Exception and Legal Hold Register

Parent PR: #672
Parent merge commit: `b6e9d0e355bead199ac642dce8fb5a6f1b06187b`
Child position: 2 of exactly 2

## Register fields
exception_id, evidence_scope, exception_type, requested_by, authority_reference, reason, start_at, review_at, affected_policy_version, access_constraints and resolution_event.

## Exception types
LEGAL_HOLD, INVESTIGATION_HOLD, SOURCE_UNAVAILABLE, RETENTION_EXTENSION and RETENTION_POLICY_CONFLICT.

## Review procedure
1. Confirm the requester's authority.
2. Pin the affected evidence scope.
3. Record the applicable policy or legal basis supplied by the authorized source.
4. Set a review date and responsible reviewer.
5. Preserve every status transition as a new event.
6. Close only with a documented resolution reference.

## Safeguards
This register does not determine legal obligations. Unclear authority or conflicting requirements are BLOCKED for authorized review.

## Acceptance criteria
Exceptions are scoped, time-bounded where appropriate, reviewed and traceable.

## Verification boundary
Documentation-only register design. No legal assessment or retention operation was performed.