# Evidence Dispute Adjudication and Resolution Record

**Parent PR:** #686  
**Parent merge commit:** `c6e124d46e8e8dc3dec43ba9725d08ad59fae1d0`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Dispute record
Capture dispute_id, contested claim, parties or roles, evidence references on each side, nature of disagreement, scope, reviewer authority, decision and rationale, unresolved dissent, and superseding reference.

## Resolution path
1. Register the disputed claim without rewriting the original.
2. Preserve supporting and conflicting evidence.
3. Identify an impartial reviewer where practical.
4. Evaluate provenance, independence, scope and timing.
5. Record RESOLVED, PARTIALLY_RESOLVED or UNRESOLVED with rationale.
6. Append a new confidence assessment if the evidence state changes.

## Acceptance
The record preserves both sides, names the adjudication basis and keeps unresolved issues visible.

## Verification boundary
Documentation-only process. No real dispute was adjudicated.
