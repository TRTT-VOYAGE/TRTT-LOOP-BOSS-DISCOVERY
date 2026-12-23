# Review Event Ordering and Correction Rules

**Parent PR:** #514
**Parent merge commit:** `99fd8d94f9bd00f36bb1861632e132765110fda0`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define ordering, timestamp handling, and append-only correction rules for review events.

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
