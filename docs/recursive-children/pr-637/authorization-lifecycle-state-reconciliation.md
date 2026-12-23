# Authorization Lifecycle State Reconciliation

**Parent PR:** #637
**Parent merge commit:** `66792d07e1a9d1b81a492d018652c5659f6640bf`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify how a reviewer reconstructs the current authorization lifecycle state from immutable lifecycle events.

## Reconciliation inputs
authorization_id, authorization_revision, lifecycle event IDs, recorded_at, effective_at, authority references, revocation references and time-source evidence.

## Reconciliation procedure
1. Retrieve the original ISSUED event and pinned authorization revision.
2. Collect all lifecycle events for that authorization_id.
3. Validate event identity, authority references and timestamp provenance.
4. Order events using recorded_at and effective_at without conflating them.
5. Apply the versioned transition rules.
6. Identify missing predecessors, conflicting successors, duplicate IDs and invalid ordering.
7. Determine current state only when required evidence is complete.
8. Preserve a new reconciliation report with all exceptions.

## Outcomes
ACTIVE, NOT_YET_ACTIVE, CONSUMED, EXPIRED, REVOKED, SUPERSEDED, INVALIDATED, NOT_VERIFIED or BLOCKED. ACTIVE does not mean that a requested operation passes its separate scope and platform checks.

## Acceptance criteria
- Lifecycle events are all retained and referenced.
- Time provenance is checked.
- Invalid sequences produce exceptions.
- Incomplete evidence does not produce ACTIVE.
- Reconciliation reports are append-only.

## Verification boundary
Documentation-only procedure. No lifecycle state engine was implemented or tested.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**