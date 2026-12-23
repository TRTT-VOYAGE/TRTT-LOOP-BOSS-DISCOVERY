# Decision Transition Invalid-State Catalog

**Parent PR:** #627
**Parent merge commit:** `05ab638caebf1b885afb3a4508c16a23f0275d19`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Catalogue invalid or ambiguous decision-state transitions so reviewers can detect them consistently.

## Exception catalog
- MISSING_AUTHORITY — DECIDED, REVOKED or SUPERSEDED lacks authority evidence.
- MISSING_PREDECESSOR — correction or supersession references an unknown event.
- INVALID_ORDER — effective/recorded ordering violates the declared transition model.
- TERMINAL_STATE_REUSE — a terminal event is treated as active without a new decision.
- CONFLICTING_SUCCESSORS — multiple incompatible successors reference the same predecessor.
- UNKNOWN_EVENT_TYPE — event type is not in the versioned registry.
- SCOPE_EXPANSION — successor changes action, actor or target scope without new authority.
- DUPLICATE_EVENT_ID — event identity is reused with conflicting payload.

## Handling
Record exception_id, affected decision_id, event_ids, detected_at, category, evidence_refs, severity, reviewer and disposition. Preserve the source events. Unresolved exceptions keep the reconstructed state NOT VERIFIED or BLOCKED.

## Acceptance criteria
- Every exception category has a clear trigger.
- Original event records remain unchanged.
- Scope expansion requires separate authority.
- Conflicting successors are visible.
- Exceptions are append-only and evidence-linked.

## Verification boundary
Documentation-only catalog. Automated invalid-transition detection is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**