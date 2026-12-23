# Review Decision Schema Versioning

**Parent PR:** #531
**Parent merge commit:** `42122973571d527ee342d942e75f60fb10c9d4b8`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define append-only versioning for changes to the review-decision evidence schema.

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
