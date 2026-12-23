# Authorization Validation Failure Catalog

**Parent PR:** #631
**Parent merge commit:** `687fefba38a2788d0de44462dcdea4913b2af4da`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Standardize failure reasons returned when an authorization record does not satisfy its declared scope or validity conditions.

## Failure catalog
- AUTHORITY_REFERENCE_MISSING
- AUTHORITY_SOURCE_UNVERIFIABLE
- ACTOR_MISMATCH
- ACTION_NOT_INCLUDED
- TARGET_MISMATCH
- EXCLUSION_MATCH
- VALIDITY_NOT_STARTED
- AUTHORIZATION_EXPIRED
- AUTHORIZATION_REVOKED
- AUTHORIZATION_SUPERSEDED
- SCOPE_AMBIGUOUS
- POLICY_CONFLICT
- PLATFORM_GATE_FAILED
- REPLAY_DETECTED
- VALIDATION_EVIDENCE_INCOMPLETE

## Failure record
Each failure records validation_id, authorization_id, failure_code, observed_at, expected_value, observed_value where safe, evidence_refs, affected scope and disposition. Never log secrets or sensitive credentials.

## Handling
A failure cannot be downgraded by retrying with broader scope. Corrected scope or authority requires a new authorization record. Platform gate failures remain independent from authorization validation.

## Acceptance criteria
- Failure codes are stable and defined.
- Sensitive values are not copied into logs.
- Failure outcomes are evidence-linked.
- Retrying does not expand scope.
- Unknown failures default to BLOCKED / NOT VERIFIED.

## Verification boundary
Documentation-only failure catalog. Validator implementation and failure-code tests are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**