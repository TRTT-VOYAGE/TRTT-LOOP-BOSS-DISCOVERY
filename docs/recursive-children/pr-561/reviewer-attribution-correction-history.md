# Reviewer Attribution Correction History

**Parent PR:** #561
**Parent merge commit:** `4edd85c77c86cc36142627f992aae40a1c578130`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify a durable history record linking each correction to the original attribution and prior corrections.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references.
3. Keep corrections and superseded observations append-only.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Do not infer identity or successful audit completion without evidence.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
