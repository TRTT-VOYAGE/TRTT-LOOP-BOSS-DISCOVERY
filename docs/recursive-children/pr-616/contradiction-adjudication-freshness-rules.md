# Contradiction Adjudication and Freshness Rules

**Parent PR:** #616
**Parent merge commit:** `a1d1613c0a4006e153cc36ba10503ae74308afef`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify how reviewers handle evidence that conflicts or becomes stale without silently discarding inconvenient observations.

## Contradiction record
Record the claim_id, each conflicting evidence_id, source revision, observed_at, relationship, scope, known limitations and reviewer rationale. Preserve all sides of a conflict.

## Adjudication procedure
1. Confirm that the sources address the same proposition, entity, scope and time period.
2. Check whether one source is primary, independently maintained, or closer to the event being described.
3. Identify whether the apparent conflict is explained by different revisions, dates, jurisdictions, or definitions.
4. Record the reasoning for any preferred interpretation.
5. If the conflict remains unresolved, mark the claim NOT VERIFIED and retain both mappings.

## Freshness rules
- Each claim type should define a review interval only when a defensible source or operational need exists.
- Record the observed_at timestamp and freshness_as_of value.
- A source does not become false merely because it is old; it may become insufficient for a current-state claim.
- Recheck volatile facts before relying on them for a current operational decision.

## Acceptance criteria
1. Conflicting evidence is retained and linked to the claim.
2. Adjudication records explain scope, source quality and timing.
3. Stale evidence is distinguished from false evidence.
4. Unresolved conflicts remain NOT VERIFIED.
5. Freshness policy never silently rewrites historical conclusions.

## Verification boundary
Documentation-only procedure. Automated freshness alerts and conflict adjudication are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**