# Review Decision Evidence Validation Rules

**Parent PR:** #513
**Parent merge commit:** `4b518221fc34b59e6ae8fb9853a6d3e7364673b7`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define consistency checks between a review decision, its evidence references, and the reviewed head SHA.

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
