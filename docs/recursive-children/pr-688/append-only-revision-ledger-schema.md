# Append-Only Revision Ledger Schema

**Parent PR:** #688  
**Parent merge commit:** `4bcb237213537d9c70fa2b9b177c2551eca7e48b`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Ledger fields
revision_id, entity_id, revision_number, prior_revision, recorded_at, actor_role, change_type, changed_fields, rationale, evidence_refs, integrity_metadata and supersedes_reference.

## Ledger invariants
- Revision numbers are unique within an entity.
- Prior-revision links cannot be silently rewritten.
- Corrections append a new row.
- A missing prior record is marked NOT VERIFIED and investigated.
- Sensitive values are not copied into public audit ledgers.

## Acceptance
A reader can reconstruct the sequence of changes and distinguish original entries from corrections.

## Verification boundary
Documentation-only schema. No live ledger was created or migrated.
