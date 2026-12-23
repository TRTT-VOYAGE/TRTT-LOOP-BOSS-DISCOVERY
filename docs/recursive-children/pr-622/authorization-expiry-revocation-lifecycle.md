# Authorization Expiry and Revocation Lifecycle

**Parent PR:** #622
**Parent merge commit:** `eaed547e91b147cf9d8e619ba816d52a447f8f57`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how authorization expiry and revocation are represented over time, including the time evidence needed to determine whether an authorization was valid at execution.

## Lifecycle events
- ISSUED — immutable authorization record created.
- ACTIVATED — validity window begins, where activation is separate from issue.
- CONSUMED — single-use authorization successfully used.
- EXPIRED — expiry boundary reached.
- REVOKED — explicit revocation event recorded.
- SUPERSEDED — a replacement authorization exists.
- INVALIDATED — integrity or authority evidence is found invalid.

## Time evidence
1. Store timestamps in UTC with explicit source and precision.
2. Preserve provider timestamp and local observation timestamp separately.
3. Record clock uncertainty where known.
4. If the time source cannot be trusted or the validity boundary cannot be evaluated, return NOT VERIFIED.
5. Expiry is evaluated using the exclusive expires_at boundary defined by the parent scope record.

## Append-only lifecycle
A lifecycle event references authorization_id, event_id, event_type, recorded_at, effective_at, authority/evidence reference and reason. Never change the original expiry or revocation event to conceal earlier state.

## Acceptance criteria
1. Lifecycle events preserve issue, expiry and revocation history.
2. Time source and precision are recorded.
3. Revocation and replacement are separate events.
4. Expired or revoked records cannot be treated as active.
5. Uncertain timing is NOT VERIFIED.

## Verification boundary
Documentation-only lifecycle specification. Time synchronization, expiry scheduler and revocation enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**