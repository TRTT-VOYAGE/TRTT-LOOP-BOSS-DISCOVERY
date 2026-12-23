# Replay Control Failure Response Runbook

**Parent PR:** #638
**Parent merge commit:** `d1fe90cbbf47edbc68cc26643dd2b01382623b15`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Provide a safe response sequence when replay protection is unavailable, inconsistent or appears to have accepted a prohibited replay.

## Response sequence
1. Record the observed validation and operation IDs.
2. Preserve relevant logs and evidence references without copying secrets.
3. Classify the event as suspected replay, altered retry, duplicate event, concurrency race or state-store failure.
4. Stop further use of the affected single-use authorization where the governing policy permits; do not perform an unapproved destructive containment action.
5. Escalate to the authorized security/Owner role with the evidence and impact scope.
6. Verify whether an external effect occurred using authoritative records.
7. Record remediation and recovery as new events.
8. Re-enable affected processing only after an authorized decision and test evidence.

## Severity guidance
CRITICAL: prohibited replay appears to have caused a protected effect.
HIGH: replay state is inconsistent or unavailable for a sensitive operation.
MEDIUM: duplicate/retry behavior is ambiguous but no effect is confirmed.
LOW: telemetry or documentation gap with no identified control failure.

## Acceptance criteria
- Evidence is preserved before remediation.
- Severity is tied to observed impact.
- Containment respects delegated authority and platform controls.
- External effects are independently verified.
- Recovery requires recorded evidence and authorization.

## Verification boundary
Documentation-only runbook. No incident response or live replay control test was performed.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**