# Escalation Routing Acknowledgement and Response States

**Parent PR:** #689  
**Parent merge commit:** `d1712d9b8d49f28e0bc91ac6252b2e9d35c541b4`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Response states
SENT, ACKNOWLEDGED, ACCEPTED, DECLINED, NEEDS_INFORMATION, UNASSIGNED and TIMED_OUT.

## Required fields
routing_event_id, escalation_id, recipient_role, sender_role, sent_at, acknowledged_at, response_state, response_reference, requested_evidence and next_action.

## Safeguards
- A sent notification is not proof of receipt.
- An acknowledgement is not acceptance of responsibility.
- Unassigned or timed-out routes remain OPEN and visible.
- Response windows must be defined by an approved policy, not invented by this template.

## Acceptance
Every routing transition has a timestamp and attributable record; no silent completion.

## Verification boundary
Documentation-only state model. No live notification or response was sent.
