# Timestamp Clock Skew Handling

**Parent PR:** #520
**Parent merge commit:** `7cddd9111f8b114a9e690bdcbca6df5c625fa192`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Document how clock skew and uncertain source clocks are represented without inventing precision.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references clearly.
3. Record uncertainty and exceptions explicitly.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Append corrections and later observations; do not erase history.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
