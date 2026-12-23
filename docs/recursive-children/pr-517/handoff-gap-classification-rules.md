# Handoff Gap Classification Rules

**Parent PR:** #517
**Parent merge commit:** `8515746103ec9b489a0a0e90d539b1c0d464cc9d`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define stable classifications for missing, conflicting, stale, inaccessible, and incomplete handoff evidence.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references clearly.
3. Keep corrections, reopened events, and superseded records append-only.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Do not claim closure or confidence without inspectable evidence.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
