# Claim Support Review Record Template

**Parent PR:** #625
**Parent merge commit:** `c825366ee792d44acc78c1441f384e77ed499820`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Standardize the evidence review record used to assign a support-strength label to an atomic claim.

## Required fields
review_id, claim_id, claim_text, claim_scope, evidence_id, source_revision, support_strength, supported_subscope, unsupported_subscope, contradictions, reviewer, reviewed_at, limitations and rationale.

## Review procedure
1. Confirm the claim is atomic and bounded by entity, time and conditions.
2. Confirm the evidence identity and immutable revision.
3. Identify the exact source passage or data element supporting the mapping.
4. Assign DIRECT, CORROBORATING, PARTIAL, CONTEXTUAL, CONTRADICTORY or NONE.
5. Record what the source does not establish.
6. Identify upstream-source duplication and independence limitations.
7. Preserve the review as a new append-only event when reassessed.

## Acceptance criteria
- All required fields are recorded or explicitly unavailable.
- The support label matches the described scope.
- Limitations and contradictory evidence remain visible.
- Review changes create new versions, not overwrites.
- The record does not imply authorization.

## Verification boundary
Documentation-only template. Automated claim/evidence mapping validation is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**