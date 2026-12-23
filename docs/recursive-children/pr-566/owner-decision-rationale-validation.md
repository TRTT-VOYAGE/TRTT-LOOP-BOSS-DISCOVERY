# Owner Decision Rationale Validation

**Parent PR:** #566
**Parent merge commit:** `6595ea740271cee3f6f4dd16d493e0477c2b20eb`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define checks that decision records contain a clear rationale, scope, and supporting evidence.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references.
3. Keep authorization and decision history traceable and append-only.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Never infer Owner approval from silence, emoji, or an unrelated action.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
