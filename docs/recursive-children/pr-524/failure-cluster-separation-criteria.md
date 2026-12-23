# Failure Cluster Separation Criteria

**Parent PR:** #524
**Parent merge commit:** `d828226908fd845f14f219e6f4a05cce0817f78b`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define evidence-based criteria for separating records previously grouped into a failure cluster.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references clearly.
3. Keep original records distinct and append corrections or reassessments.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Do not infer causation or impact without inspectable evidence.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
