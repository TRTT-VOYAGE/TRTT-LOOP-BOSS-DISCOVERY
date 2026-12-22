# Evidence Capture Package Completeness Check

Parent: PR #317 — Shell Evidence Capture Review Checklist

## Required package components
| Component | Required? | Present? | Exact reference | Result |
|---|---|---|---|---|
| Command and working directory | Yes | | | NOT TESTED |
| Shell/runtime version | Yes | | | NOT TESTED |
| Verifier revision | Yes | | | NOT TESTED |
| Input artifact identities | Yes | | | NOT TESTED |
| stdout | Yes | | | NOT TESTED |
| stderr | Yes | | | NOT TESTED |
| Exit status | Yes | | | NOT TESTED |
| UTC capture timestamp | Yes | | | NOT TESTED |
| Reviewer record | Where required | | | NOT TESTED |

## Decision
A package is complete only for the stated review purpose. Missing mandatory components result in NOT TESTED or BLOCKED, never inferred PASS.

## Preservation
Add a new package record for each run. Do not overwrite previous captures or reuse identifiers.

## Boundary
This is a checklist and does not create, upload, or retain artifacts.