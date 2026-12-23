# Source Change Severity Classification

**Parent PR:** #521
**Parent merge commit:** `3677c34e47745ba5c41bb912808eb1e81985f04f`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Classify source changes by potential impact on downstream evidence and dependent records.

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
