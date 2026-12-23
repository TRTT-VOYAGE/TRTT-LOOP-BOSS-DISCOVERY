# Verifier Conformance Deviation Register

Parent: PR #315 — Verifier Contract Conformance Review

## Purpose
Record each observed deviation between documented behavior and a pinned implementation revision.

| Deviation ID | Contract reference | Observed behavior | Reproduction evidence | Severity | Follow-up |
|---|---|---|---|---|---|
| | | | NOT TESTED | | |

## Rules
- Record exact source and test revisions.
- Separate reproducible deviations from suspected issues.
- Preserve failing output and test logs.
- Do not change the contract retrospectively to make a failure appear compliant.
- Track remediation in a separate PR and link the exact fix.
- Re-test after remediation and append a new result.

## Boundary
No deviations are asserted by this empty register. It does not authorize implementation changes.