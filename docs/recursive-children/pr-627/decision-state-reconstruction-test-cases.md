# Decision State Reconstruction Test Cases

**Parent PR:** #627
**Parent merge commit:** `05ab638caebf1b885afb3a4508c16a23f0275d19`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define representative test scenarios for a future decision-ledger state reconstruction implementation.

## Test cases
| Scenario | Expected result |
|---|---|
| PROPOSED followed by valid DECIDED | DECIDED with authority reference |
| PROPOSED followed by DEFERRED | DEFERRED; no execution permission |
| DECIDED followed by valid REVOKED | REVOKED from effective time |
| DECIDED followed by SUPERSEDED with successor | Prior decision retained; successor current |
| CORRECTED event references exact prior event | Corrected interpretation plus full history |
| Missing authority reference | BLOCKED |
| Unknown predecessor | NOT VERIFIED |
| Two conflicting successors | BLOCKED pending adjudication |
| Duplicate event ID with changed payload | Integrity failure |
| Late-arriving event | Reconcile; preserve receipt and effective times |

## Test data requirements
Use synthetic identifiers and timestamps. Do not include production secrets, personal records or real authorization credentials. Each case must state expected reconstructed state and exception list.

## Acceptance criteria
- Positive and negative cases are represented.
- Deferred and proposed states are never treated as approval.
- Conflicts and missing authority fail closed.
- Test fixtures are synthetic and reproducible.
- These cases are not claimed as executed tests.

## Verification boundary
Test design only. No executable state reconstruction tests were run for this document.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**