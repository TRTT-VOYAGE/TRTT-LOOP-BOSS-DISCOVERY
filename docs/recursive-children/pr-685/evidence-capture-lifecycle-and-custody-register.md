# Evidence Capture Lifecycle and Custody Register

**Parent PR:** #685  
**Parent merge commit:** `3065a3cfd2d0b2ad30a5bf3068a1e80d1a04c266`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Lifecycle
PREPARED → CAPTURED → INTEGRITY_CHECKED → REGISTERED → RETAINED → SUPERSEDED.
A failed or skipped stage must be recorded with a reason; never imply successful custody from a missing transition.

## Custody events
Record event_id, evidence_id, event_type, actor role, timestamp, source and destination reference, integrity result, scope, and prior-event reference. Avoid secrets and unnecessary personal data.

## Safeguards
- Preserve original capture metadata.
- Distinguish source creation time from capture time.
- Record every transformation and transfer.
- Mark unavailable checks NOT VERIFIED.
- A custody record is not proof that source content is true.

## Acceptance
Every lifecycle transition is attributable, ordered and linked to its evidence record. Gaps remain explicit.

## Verification boundary
Documentation-only register. No evidence was captured or transferred.
