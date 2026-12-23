# Replay Incident Recovery Verification Checklist

**Parent PR:** #670
**Parent merge commit:** `34f240a884e548683358821386166ed9296b1efc`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define evidence required before an affected replay-protected workflow is considered recovered.

## Checklist
- Is the incident classification supported by preserved evidence?
- Is the authoritative authorization and revocation state confirmed?
- Is the replay-state store healthy and its revision pinned?
- Have duplicate or uncertain external effects been reconciled?
- Have synthetic regression scenarios passed in an isolated environment?
- Are unresolved consumers, caches or replicas listed?
- Has an authorized reviewer approved resumption?
- Is the recovery event linked to the original incident?
- Are limitations and untested paths still visible?

## Recovery outcomes
RECOVERY_VERIFIED, PARTIALLY_VERIFIED, NOT_VERIFIED or BLOCKED. A recovery decision is scoped to the named workflow and tested revision.

## Acceptance criteria
- Every checklist item has an evidence reference or explicit exception.
- No production recovery is inferred from documentation alone.
- Resumption authority is recorded.
- The original incident history remains append-only.

## Verification boundary
Documentation-only checklist. No recovery test or production resumption was performed.