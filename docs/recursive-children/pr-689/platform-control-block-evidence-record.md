# Platform Control Block Evidence Record

**Parent PR:** #689  
**Parent merge commit:** `d1712d9b8d49f28e0bc91ac6252b2e9d35c541b4`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Block record
block_id, affected_repository_or_resource, control_name, observed_state, timestamp, actor_role, operation_attempted, platform_response_reference, required remediation path and unblock evidence.

## Rules
- Do not bypass required reviews, checks, rulesets or access controls.
- Distinguish platform-enforced blocks from missing evidence or local process holds.
- Do not claim a control is cleared until a new authoritative read confirms it.
- Escalate permission or policy changes through the authorized administrator.

## Acceptance
The block is reproducible from evidence, and its resolution path is explicit without weakening the control.

## Verification boundary
Documentation-only record. No platform control was changed or bypassed.
