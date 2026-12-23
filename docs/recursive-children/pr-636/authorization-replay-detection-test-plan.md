# Authorization Replay Detection Test Plan

**Parent PR:** #636
**Parent merge commit:** `42981b4cc2539caf314830210d343622d4d32d0e`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define future synthetic tests for replay and idempotency controls.

## Test scenarios
1. First valid use of a single-use authorization.
2. Exact retry with the same operation ID and identical canonical payload.
3. Reuse of the same operation ID with altered action.
4. Reuse with altered target or scope.
5. Second distinct operation using an already consumed grant.
6. Concurrent requests attempting to consume the same grant.
7. Replay after expiry.
8. Replay after revocation.
9. Duplicate event ID with a changed payload.
10. Validation when replay-state storage is unavailable.

## Expected outcomes
- Identical retries return the prior result without duplicating the protected effect.
- Altered replays are rejected as integrity conflicts.
- Second use of a consumed single-use grant is blocked.
- Concurrent requests produce at most one successful consumption.
- Expired/revoked grants fail closed.
- Unavailable replay state is BLOCKED or NOT VERIFIED, never PASS.

## Test safety
Use synthetic actors, resources, grants and isolated storage. Do not exercise production authorization or external side effects.

## Acceptance criteria
- All listed scenarios have expected outcomes.
- Concurrency behavior is specified.
- Test data is synthetic.
- No production access is implied.
- Execution status is reported separately from this plan.

## Verification boundary
Test plan only. No replay tests were executed.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**