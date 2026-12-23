# Authorization Replay Protection and Validation Log

**Parent PR:** #622
**Parent merge commit:** `eaed547e91b147cf9d8e619ba816d52a447f8f57`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify the audit record for authorization validation attempts and the evidence required to prevent accidental reuse of single-use grants.

## Validation log fields
- validation_id and authorization_id
- operation_id and request_correlation_id
- actor_identity and target_resource
- requested_action and requested_scope
- authorization_revision
- validation_started_at and validation_completed_at
- identity_result, scope_result, time_result and status_result
- platform_gate_result
- final_outcome and reason
- evidence_refs

## Replay protection requirements
1. A single-use authorization must be consumed atomically with the protected operation or through an equivalent proven transaction boundary.
2. A repeated operation_id with identical request content is recognized as a retry.
3. Reuse of an operation_id with changed action, target or scope is an integrity conflict.
4. A second distinct operation using a consumed authorization is BLOCKED.
5. If atomic consumption cannot be demonstrated, do not claim replay protection; mark it NOT TESTED and block where single-use is required.

## Audit rules
- Log both successful and rejected validation attempts.
- Do not store credentials or secrets in validation logs.
- Keep log records append-only and access-controlled.
- A PASS in the validation log describes that attempt only and does not waive platform checks for later attempts.

## Acceptance criteria
1. Every attempt has a unique validation_id and operation correlation.
2. Retries and altered replays are distinguishable.
3. Single-use consumption is auditable.
4. Logs exclude secrets.
5. Runtime replay resistance remains NOT TESTED until implemented and exercised.

## Verification boundary
Documentation-only specification. Atomic consume, replay detection, log integrity and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**