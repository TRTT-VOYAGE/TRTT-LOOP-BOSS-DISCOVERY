# Delegated Authority Boundary and Handoff

**Parent PR:** #683  
**Parent merge commit:** `a389f7a990a10f1637db0b2568dba5ab34656fa5`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Handoff record
- handoff_id and originating escalation_id;
- requested action and bounded scope;
- authority basis and applicable repository/platform controls;
- current evidence and verification status;
- receiving role and acknowledgement;
- explicit exclusions and unresolved risks;
- decision required, deadline condition and return path.

## Authority checks
- Confirm the requested action is within documented delegation.
- Separate permission to prepare a change from permission to merge, release or deploy.
- Preserve mandatory human reviews and platform-enforced controls.
- Treat missing authority evidence as BLOCKED, not implied consent.
- Record any scope expansion as a new decision request.

## Handoff lifecycle
PREPARED → ACKNOWLEDGED → ACCEPTED or DECLINED → DECISION_RECORDED → CLOSED.
A declined or unacknowledged handoff remains discoverable and is not treated as completed.

## Acceptance criteria
- Sender, receiver, authority basis and scope are traceable.
- Decision and execution remain separate.
- No handoff creates permissions or bypasses controls.

## Verification boundary
Documentation-only handoff model. No permission, role or access setting was changed.
