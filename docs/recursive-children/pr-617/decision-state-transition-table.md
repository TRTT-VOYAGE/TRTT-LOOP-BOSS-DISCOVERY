# Decision State Transition Table

**Parent PR:** #617
**Parent merge commit:** `df9e08ebadb8e7054f44fe6a9af15f599aa0c0c7`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Make the conceptual event transitions in the parent specification explicit and reviewable.

## Transition table
| Current disposition | New event | Required guard |
|---|---|---|
| No recorded disposition | PROPOSED | Stable decision_id and source request |
| PROPOSED | DECIDED | Explicit authority evidence and bounded outcome |
| PROPOSED | DEFERRED | Deferral reason and next review condition, if known |
| DEFERRED | DECIDED | New explicit decision evidence |
| DECIDED | REVOKED | Authority evidence and effective time |
| DECIDED | SUPERSEDED | Reference to replacement decision/event |
| Any recorded state | CORRECTED | Exact prior event reference and correction reason |
| REVOKED or SUPERSEDED | New DECIDED | New event and new authority evidence; no mutation of prior history |

## Guard conditions
1. No transition may infer approval from a missing response.
2. A correction cannot change the prior event in place.
3. A replacement decision must carry its own authority evidence.
4. The table describes record semantics; it does not grant execution permission.
5. Invalid or unrecognized transitions are retained as exceptions and marked BLOCKED pending review.

## Acceptance criteria
1. Every transition has a named guard condition.
2. Deferred and proposed states are non-approval states.
3. Revocation and supersession preserve the earlier disposition.
4. Corrections point to exact prior events.
5. Runtime transition enforcement remains NOT TESTED.

## Verification boundary
Documentation-only transition reference. State-machine implementation and enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**