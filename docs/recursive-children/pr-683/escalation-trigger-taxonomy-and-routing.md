# Escalation Trigger Taxonomy and Routing

**Parent PR:** #683  
**Parent merge commit:** `a389f7a990a10f1637db0b2568dba5ab34656fa5`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Trigger classes
- EVIDENCE_GAP: required evidence is absent or inaccessible.
- INTEGRITY_CONCERN: provenance, digest or chain-of-custody is uncertain.
- AUTHORITY_CONFLICT: requested action exceeds or conflicts with delegated authority.
- EXTERNAL_EFFECT: impact on an external consumer or service is uncertain.
- CONTROL_BLOCK: a required review, check, ruleset or platform control prevents progress.
- SCOPE_CHANGE: new facts materially change the bounded task or risk.

## Routing requirements
For each trigger, record:
- trigger_id, class, timestamp and originating record;
- observed condition without speculative language;
- affected scope and evidence references;
- accountable role and receiving role;
- urgency rationale and acknowledgement state;
- required decision or evidence to unblock;
- closure or superseding reference.

## Routing safeguards
- A route is not a permission grant.
- If the responsible role is unknown, mark UNASSIGNED and keep the item BLOCKED.
- Security or authorization concerns use the approved security escalation path.
- Platform controls are resolved only through their authorized process.

## Acceptance criteria
- Every trigger maps to a role and required record.
- Unknown routing remains visible.
- Escalation does not silently authorize remediation.

## Verification boundary
Documentation-only taxonomy. No live escalation channel or notification was exercised.
