# Delegation Evidence Expiry and Revalidation

**Parent PR:** #630
**Parent merge commit:** `2822d2e99cd6332671092e0dc71ec5ccc524fe95`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify when a previously valid delegation assessment must be rechecked before a later action.

## Revalidation triggers
- Delegation validity window has expired or is near expiry.
- Scope, actor, target repository or action has changed.
- Owner revocation, supersession or policy update is observed.
- Repository governance or branch protection has changed.
- Required checks, review requirements or permissions have changed.
- An incident or contradictory authority record affects the delegation.
- A material side effect is newly identified.

## Procedure
1. Retrieve the exact delegation version and source evidence.
2. Check validity, actor, action and target scope.
3. Check current repository policy and platform requirements.
4. Compare the proposed operation with the prior assessment.
5. Append a new revalidation record and outcome.
6. Stop when a required source is inaccessible or stale.

## Acceptance criteria
- Revalidation triggers are explicit.
- A prior PASS is not reused after material scope change.
- Revoked or expired delegation is not treated as active.
- New assessments preserve prior records.
- Unknown current state is NOT VERIFIED.

## Verification boundary
Documentation-only procedure. Automated policy-change detection and delegation revalidation are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**