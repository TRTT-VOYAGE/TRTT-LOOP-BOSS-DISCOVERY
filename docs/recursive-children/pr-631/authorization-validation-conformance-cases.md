# Authorization Validation Conformance Cases

**Parent PR:** #631
**Parent merge commit:** `687fefba38a2788d0de44462dcdea4913b2af4da`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define synthetic cases against which a future authorization validator can be assessed.

## Conformance cases
| Case | Expected outcome |
|---|---|
| Actor, action, target and time all match | PASS for authorization dimensions only |
| Actor differs from authorized actor | FAIL |
| Action not explicitly included | FAIL |
| Target resource differs | FAIL |
| Exclusion matches requested operation | FAIL |
| Authorization not yet active | BLOCKED |
| Authorization expired | FAIL |
| Revocation event is effective | FAIL |
| Authority source inaccessible | NOT VERIFIED |
| Scope wildcard is ambiguous | NOT VERIFIED |
| GitHub required check is pending | BLOCKED at platform gate |
| Replayed single-use authorization | BLOCKED |

## Fixture rules
Use synthetic actor IDs, resource names and timestamps. Each case records input, expected result, failure code and rationale. Do not include production tokens or live credentials.

## Acceptance criteria
- Positive and negative cases are represented.
- Authorization and platform results are separate.
- Ambiguous evidence never passes.
- Fixtures are safe and reproducible.
- The cases are not described as executed tests.

## Verification boundary
Test design only. No executable conformance suite was run for this document.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**