# Authorization Lifecycle Exception Remediation

**Parent PR:** #637
**Parent merge commit:** `66792d07e1a9d1b81a492d018652c5659f6640bf`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define safe remediation for incomplete, contradictory or invalid authorization lifecycle histories.

## Exception categories
MISSING_ISSUE_EVENT, MISSING_AUTHORITY, TIME_SOURCE_UNTRUSTED, DUPLICATE_EVENT, CONFLICTING_SUCCESSORS, UNKNOWN_EVENT, INVALID_TRANSITION, REVOCATION_UNCONFIRMED and REVISION_MISMATCH.

## Remediation rules
1. Never edit or delete the original lifecycle event.
2. Seek authoritative evidence for missing or disputed events.
3. Add a correction or clarification event that references the original.
4. If a valid replacement authorization is required, create a new authorization_id or revision according to the governing policy.
5. Do not reactivate an expired or revoked authorization by changing timestamps.
6. Keep the affected operation BLOCKED until required evidence is restored.

## Remediation record
exception_id, authorization_id, affected_event_ids, detected_at, category, evidence_refs, remediation_action, authority_reference, reviewer and outcome.

## Acceptance criteria
- Original lifecycle evidence is preserved.
- Remediation is evidence-backed.
- Expired/revoked records are not silently reactivated.
- Replacement authorization is distinct.
- Unresolved exceptions remain visible.

## Verification boundary
Documentation-only procedure. Automated remediation and enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**