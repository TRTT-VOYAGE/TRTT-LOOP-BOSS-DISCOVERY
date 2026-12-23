# Claim Support Strength Rubric

**Parent PR:** #616
**Parent merge commit:** `a1d1613c0a4006e153cc36ba10503ae74308afef`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how a reviewer records the strength and scope of an evidence-to-claim relationship without overstating what a source establishes.

## Claim decomposition
A claim should be split when it contains multiple independently testable propositions, different time periods, or distinct actors/resources. Each proposition receives its own claim_id and evidence mapping.

## Support-strength labels
- DIRECT — the source explicitly records the proposition within the same scope.
- CORROBORATING — the source independently supports the proposition but does not establish it alone.
- PARTIAL — the source supports only a subset or narrower condition.
- CONTEXTUAL — the source provides background but does not establish the proposition.
- CONTRADICTORY — the source conflicts with the proposition.
- NONE — the source does not address the proposition.

## Scoring restrictions
Do not collapse these labels into a numeric confidence score unless a separately reviewed methodology defines the calculation, calibration dataset and limitations. Multiple copies of the same upstream source are not independent corroboration.

## Acceptance criteria
1. Compound claims are decomposed into atomic propositions.
2. Every mapping states its support strength and scope.
3. Duplicate-origin sources are not counted as independent corroboration.
4. Contradictory evidence remains visible.
5. A support label is not an authorization or approval.

## Verification boundary
Documentation-only rubric. Automated claim decomposition, scoring, calibration and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**