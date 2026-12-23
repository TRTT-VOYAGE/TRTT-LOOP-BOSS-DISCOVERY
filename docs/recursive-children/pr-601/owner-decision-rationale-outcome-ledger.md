# Owner Decision Rationale Outcome Ledger

**Parent PR:** #601
**Parent merge commit:** `e6c4532f86dabcb69607d4e3a7a4deaecd578682`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how the outcome of an Owner decision is recorded and how later changes remain traceable without overwriting the original rationale.

## Required outcome-entry fields
- `decision_id`: stable identifier linking the outcome to its decision record.
- `event_id`: unique identifier for this ledger entry.
- `event_type`: DECIDED, DEFERRED, REVOKED, SUPERSEDED, or CORRECTED.
- `outcome`: exact recorded disposition, including any scope limits.
- `authority_reference`: source that demonstrates the Owner's decision.
- `effective_at`: timestamp with timezone.
- `supersedes_event_id`: prior event identifier when this entry changes an earlier state.
- `evidence_refs`: evidence identifiers supporting the entry.

## Append-only rules
1. Never edit or delete an earlier outcome entry to make it agree with a later decision.
2. Record a correction or revocation as a new event linked to the prior event.
3. Preserve the original decision scope and effective time.
4. Distinguish an explicit decision from a pending or unanswered request.
5. If authority evidence is absent or ambiguous, mark the outcome BLOCKED or NOT VERIFIED.

## Acceptance criteria
1. Every outcome entry links to one stable decision identifier.
2. Corrections identify the exact event they supersede.
3. The ledger can reconstruct the decision history in event order.
4. No entry claims technical enforcement or runtime execution.

## Verification boundary
Documentation-only specification. Ledger implementation, automated validation, and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
