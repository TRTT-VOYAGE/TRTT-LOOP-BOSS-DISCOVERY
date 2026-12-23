# Replay Evidence Integrity Validation

**Parent PR:** #669
**Parent merge commit:** `aea50057b3ac6626760a0d4caa458fddd0251f34`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define validation rules for evidence records used to support replay-control conclusions.

## Validation rules
- Require a stable replay_review_id and operation_id.
- Pin the authorization revision and canonical request digest.
- Distinguish source observation time from record-ingestion time.
- Verify that evidence references resolve to the declared source and revision.
- Preserve expected_result and observed_result as separate fields.
- Reject duplicate evidence identifiers with conflicting content.
- Mark missing, inaccessible or mutable source evidence NOT VERIFIED.
- Never store credentials, tokens or secret request payloads.

## Result states
PASS, FAIL, NOT VERIFIED, NOT TESTED and BLOCKED. PASS applies only to the explicitly tested evidence record and scope.

## Acceptance criteria
- Every integrity rule has a testable expected outcome.
- Missing provenance cannot be silently promoted to PASS.
- Corrections append a new event linked to the prior record.
- Validation output identifies its rule-set version.

## Verification boundary
Documentation-only validation contract. No executable validator or replay system was run.