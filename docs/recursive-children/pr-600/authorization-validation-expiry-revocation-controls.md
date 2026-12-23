# Authorization Validation, Expiry and Revocation Controls

**Parent PR:** #600
**Parent merge commit:** `49f8b428390b22c3ad8822182694d469328878b1`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define the checks that a future authorization service or operator should perform before relying on an authorization record. This document does not implement or activate such a service.

## Validation sequence
1. Resolve the authorization_id and retrieve its immutable record revision.
2. Verify the authorizer identity and authority_evidence_ref.
3. Confirm actor_identity matches the executing actor.
4. Confirm action_verb and target_resource exactly match the proposed operation.
5. Confirm the requested operation is within scope_inclusions and not in scope_exclusions.
6. Check current time against valid_from and expires_at.
7. Check that status is ACTIVE and not revoked, expired, or already consumed.
8. Confirm all repository-specific and platform-enforced reviews, checks, permissions and security controls independently.
9. Record the validation outcome and evidence references before execution.

## Expiry and revocation
- Expired authorization cannot be reused.
- Revocation is a new append-only event referencing the authorization_id and effective time.
- A revoked authorization remains in history and must not be reactivated by editing the old record.
- A replacement requires a new authorization_id and a new explicit authority reference.
- Clock uncertainty or missing validity fields results in NOT VERIFIED or BLOCKED.

## Replay and single-use controls
- A single-use authorization must be atomically marked consumed before a second execution can be accepted.
- Duplicate requests should be correlated to a stable operation identifier.
- A repeated request must not silently extend scope or validity.
- If replay resistance cannot be established, the control is NOT TESTED and the action remains blocked where single-use is required.

## Validation result
Use PASS only when identity, scope, validity, status and independent platform gates all pass. Use FAIL for a confirmed mismatch, EXPIRED for an elapsed validity window, REVOKED for a revoked record, NOT VERIFIED for missing evidence, and BLOCKED for unmet dependencies or platform controls.

## Acceptance criteria
1. Validation checks actor, action, target, scope, time and status.
2. Expiry and revocation preserve the original authorization record.
3. Replays and duplicate submissions are explicitly handled.
4. Platform controls are checked independently and never bypassed.
5. Every validation outcome is timestamped and evidence-linked.

## Verification boundary
Documentation-only specification. Validation service, atomic consumption, replay protection, expiry and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**