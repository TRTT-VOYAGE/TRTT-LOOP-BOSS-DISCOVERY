# Authorization Replay Threat Model

**Parent PR:** #636
**Parent merge commit:** `42981b4cc2539caf314830210d343622d4d32d0e`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Identify replay risks affecting authorization validation and single-use operation records.

## Threat scenarios
- Reuse of a previously consumed authorization.
- Repetition of an operation with altered target or action.
- Replayed validation request after expiry or revocation.
- Duplicate event submission with changed payload.
- Concurrent requests racing to consume a single-use grant.
- Reuse of stale cached authorization state.
- Correlation-ID collision or untrusted client-generated identifiers.

## Mitigation requirements
1. Bind authorization to actor, action, target, scope and validity window.
2. Use server-controlled or collision-resistant operation identities.
3. Enforce atomic single-use consumption where single-use is required.
4. Bind idempotency keys to canonical request content.
5. Recheck revocation and expiry at the protected operation boundary.
6. Log replay rejection without recording secrets.
7. Fail closed when replay state cannot be checked.

## Acceptance criteria
- Threats are mapped to specific control requirements.
- Concurrent consumption is explicitly addressed.
- Stale caches are included.
- Mitigations are not claimed as implemented without evidence.
- Threat-model updates are versioned.

## Verification boundary
Documentation-only threat model. No penetration test or replay-control implementation was performed.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**