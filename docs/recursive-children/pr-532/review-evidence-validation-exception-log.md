# Review Evidence Validation Exception Log

**Parent PR:** #532
**Parent merge commit:** `e2109557313ea6029b76d96bb92e8c837d84a243`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how evidence validation exceptions are documented, reviewed, and later resolved.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references clearly.
3. Keep corrections and superseded observations append-only.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Do not treat schema validity as proof of decision correctness.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
