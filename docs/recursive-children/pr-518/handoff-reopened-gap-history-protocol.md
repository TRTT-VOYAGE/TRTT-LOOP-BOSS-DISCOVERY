# Handoff Reopened Gap History Protocol

**Parent PR:** #518
**Parent merge commit:** `a7846aae8c6b0f45dfda3a895c1702f054125ade`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how a previously closed gap is reopened as a new event while preserving its prior closure record.

## Acceptance criteria
1. Preserve exact parent lineage and unique child identity.
2. Define scope, required fields, and evidence references clearly.
3. Keep corrections, reopened events, and superseded records append-only.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Do not claim closure or confidence without inspectable evidence.
6. Keep this child independently reviewable from its sibling.

## Verification boundary
Documentation-only. Runtime enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
