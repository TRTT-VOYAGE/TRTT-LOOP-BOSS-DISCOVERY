# Review Event Clock Consistency

**Parent PR:** #533
**Parent merge commit:** `90ed5dd6186fef8d8388867f5854f97ab70e8555`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how event timestamps and clock uncertainty are represented in review history.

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
