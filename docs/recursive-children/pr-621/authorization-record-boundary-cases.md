# Authorization Record Boundary Cases

**Parent PR:** #621
**Parent merge commit:** `682a028fcac9b39588f8ad8a9d831afe7640a6a0`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Illustrate how the proposed authorization record should behave at scope and validity boundaries.

## Cases
| Case | Expected assessment | Reason |
|---|---|---|
| Exact actor, action, target and active window | Potentially PASS | All scope fields match; platform gates still apply |
| Actor differs from record | FAIL | Actor binding mismatch |
| Target repository differs | FAIL | Resource outside authorization |
| Requested action omitted from scope | BLOCKED | No implicit permission |
| Action appears in exclusions | FAIL | Exclusion takes precedence |
| Current time is before valid_from | BLOCKED | Authorization not yet active |
| Current time equals expires_at | EXPIRED | Expiry boundary is exclusive |
| Authority source cannot be verified | NOT VERIFIED | Provenance is insufficient |
| Scope uses ambiguous wildcard | NOT VERIFIED | Expansion is unclear |
| GitHub required review is missing | BLOCKED | Platform gate independently applies |

## Interpretation rules
- A potentially valid authorization is not proof that an operation is platform-permitted.
- A record cannot authorize a different actor through delegation unless that delegation is explicitly recorded.
- A record that is valid for one repository does not automatically cover sibling repositories.
- A broad description such as “finish the project” is not a precise action scope.

## Acceptance criteria
1. Each case has a distinct expected assessment.
2. Platform permission is separate from Owner authorization.
3. Scope is never expanded by analogy.
4. Ambiguity is labelled rather than guessed.
5. Examples remain illustrative, not active authorizations.

## Verification boundary
Documentation-only examples. Automated boundary tests and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**