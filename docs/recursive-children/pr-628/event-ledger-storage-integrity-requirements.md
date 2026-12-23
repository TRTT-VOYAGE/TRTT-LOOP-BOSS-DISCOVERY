# Event Ledger Storage Integrity Requirements

**Parent PR:** #628
**Parent merge commit:** `e58f16e7ebe39973915f7b90c5195dd49f3b0850`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Describe storage properties needed to preserve decision events and support reliable audit reconstruction.

## Requirements
1. Persist event_id, decision_id, schema_version, recorded_at, effective_at and payload digest.
2. Enforce uniqueness of event_id within its declared identity domain.
3. Reject mutation of an accepted event; corrections are new events.
4. Preserve ordering metadata without assuming arrival order equals effective order.
5. Record actor and authority/evidence references for privileged event types.
6. Protect records against unauthorized modification and disclosure.
7. Document backup, restore and retention behavior without claiming immutability unless technically enforced and tested.

## Integrity evidence
A future implementation should produce verifiable evidence for write authorization, event digest validation, duplicate handling, backup/restore and audit access. Hash chains or signatures are useful only when key management and verification are also specified.

## Acceptance criteria
- Required fields and uniqueness boundary are explicit.
- Corrections do not mutate history.
- Storage protections are evidence-backed.
- Backup and restore limitations are documented.
- No storage guarantee is claimed without tests.

## Verification boundary
Documentation-only requirements. Database schema, access controls, cryptographic integrity and restore testing are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**