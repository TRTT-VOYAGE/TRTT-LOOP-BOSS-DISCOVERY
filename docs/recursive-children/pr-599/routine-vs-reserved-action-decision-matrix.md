# Routine vs Reserved Action Decision Matrix

**Parent PR:** #599
**Parent merge commit:** `97e147233b620be3ead8b13e84a4333f6eff2109`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define a preflight decision matrix that distinguishes routine delegated work from Owner-reserved actions before execution.

## Classification matrix

| Question | If YES | If NO |
|---|---|---|
| Does the action delete, rewrite, or irreversibly alter history or data? | Reserved; stop for explicit authority | Continue |
| Does it change access, security, secrets, rulesets, or branch protections? | Reserved; stop for explicit authority | Continue |
| Does it publish, deploy, release, or activate a live integration? | Reserved; stop for explicit authority | Continue |
| Does it create a financial, legal, or external commitment? | Reserved; stop for explicit authority | Continue |
| Does it disclose private or restricted information? | Reserved; stop for explicit authority | Continue |
| Is the exact scope covered by a current delegation? | Continue to platform preflight | Not authorized; stop |
| Are all platform-required checks, reviews and permissions satisfied? | Execute only if all other gates pass | BLOCKED; do not bypass |

## Preflight record
Record:
- requested_action and intended_outcome
- target_repository_or_service
- exact_scope and exclusions
- delegation_reference and validity
- reserved_action_classification
- required_reviews_and_checks
- data_sensitivity_boundary
- expected_side_effects
- final_preflight_status

## Decision outcomes
- ROUTINE_DELEGATED — exact scope is covered by active delegation and platform controls permit execution.
- OWNER_AUTHORIZATION_REQUIRED — action falls into a reserved category.
- BLOCKED — a required review, check, permission, dependency or safety condition is missing.
- NOT VERIFIED — the available evidence cannot establish the classification or delegation scope.

## Acceptance criteria
1. Each action is classified before execution.
2. Unclear or mixed-scope requests default to reserved or NOT VERIFIED.
3. Delegation is checked separately from platform permission.
4. Required platform controls are never bypassed.
5. The preflight outcome and evidence references are retained append-only.

## Verification boundary
Documentation-only matrix. Automated classification and policy enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**