# Handoff Source Commit Pinning Standard

**Parent PR:** #515
**Parent merge commit:** `22679d03448eb7605d4d2b42686351e168b826dd`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how handoff records pin immutable commit references rather than relying only on moving branch names.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references clearly.
3. Keep corrections and superseded records append-only.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Do not treat accessibility as proof of authenticity or correctness.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
