# Reopened Gap Regression Checklist

**Parent PR:** #542
**Parent merge commit:** `a9669035bb08256cf31e1f7ce4cbb915dec78acf`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define checks to determine whether a reopened gap affects prior closure evidence or dependent records.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references clearly.
3. Keep prior decisions and closure records append-only.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Do not claim independence, closure, or regression without evidence.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
