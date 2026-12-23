# Source Change Event Taxonomy

**Parent PR:** #508
**Parent merge commit:** `8d924800d5bd120ecc5729a2400a62845dbdb71a`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Classify source changes such as additions, removals, redirects, schema changes, and content revisions.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references clearly.
3. Keep corrections and superseded records append-only.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Do not treat hashes or documentation as proof of source truth.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
