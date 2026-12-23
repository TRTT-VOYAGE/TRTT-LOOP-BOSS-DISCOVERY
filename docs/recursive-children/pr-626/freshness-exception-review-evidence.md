# Freshness Exception Review Evidence

**Parent PR:** #626
**Parent merge commit:** `d6fc7b774ecb5c8eb50a1927269120e452df3443`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define the record needed when a source cannot be refreshed within the expected review window.

## Required fields
freshness_exception_id, claim_id, evidence_id, freshness_policy_version, last_verified_at, review_due_at, observed_at, exception_reason, decision_impact, compensating_evidence, reviewer, disposition and next_review_condition.

## Dispositions
- ACCEPT_WITH_LIMITATION — historical use only, with explicit scope.
- REPLACE_WITH_NEW_EVIDENCE — new evidence record required.
- DEFER_DECISION — current decision waits for refreshed evidence.
- NOT_VERIFIED — available evidence is insufficient.
- BLOCKED — required evidence cannot be obtained and no safe alternative exists.

## Rules
1. A freshness exception cannot silently extend the review interval.
2. Compensating evidence is independently identified and assessed.
3. The original source and previous review remain unchanged.
4. Any temporary acceptance states its scope and expiry/review condition.
5. Reassessment creates a new event.

## Acceptance criteria
- Exception reason and decision impact are explicit.
- Compensating evidence is separately verified.
- Temporary limitations are bounded.
- Historical observations remain intact.
- A freshness exception is not an approval to proceed.

## Verification boundary
Documentation-only record. Automated freshness exception handling is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**