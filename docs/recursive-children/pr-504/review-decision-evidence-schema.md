# Review Decision Evidence Schema

**Status:** Proposed child artifact  
**Parent PR:** #504  
**Parent merge commit:** `e74f0c8a0ee3caab94a35c153e26724c79b468ea`  
**Child position:** 1 of exactly 2  
**Governance:** Append-only; deletion zero

## Purpose

Define a minimal structured record for review decisions, commit SHA, reviewer, state, and evidence references.

## Acceptance criteria

1. Preserve exact parent PR and merge commit references.
2. Keep this artifact distinct from its sibling.
3. Record source, actor, timestamp, decision state, and exact commit where applicable.
4. Label missing evidence NOT TESTED, TODO, or BLOCKED.
5. Append corrections; do not silently rewrite history.
6. Treat documentation as a specification, not proof of runtime enforcement.

## Verification boundary

Documentation-only. Runtime enforcement and live operation are NOT TESTED.

---
**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
