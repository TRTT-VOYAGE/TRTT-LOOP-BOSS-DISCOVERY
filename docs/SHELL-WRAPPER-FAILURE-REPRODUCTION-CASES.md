# Shell Wrapper Failure Reproduction Cases

Parent: PR #334 — Shell Wrapper Exit-Code Risk Register

## Purpose
Provide a controlled record for reproducing wrapper failures using synthetic inputs and isolated test fixtures.

## Case record
| Field | Required content |
|---|---|
| Case ID | Stable unique identifier |
| Wrapper revision | Exact commit SHA |
| Platform | OS and shell version |
| Synthetic input | Sanitized fixture reference |
| Expected outcome | Explicit code and classification |
| Observed outcome | Captured result, or NOT TESTED |
| Evidence | Log/artifact digest and path |
| Reviewer | Independent reviewer or TODO |

## Minimum scenarios
1. Missing required argument.
2. Invalid option value.
3. Child process returns non-zero.
4. Output stream is unavailable.
5. Interruption is reported by the host environment.

## Safety
Do not run destructive commands or use production secrets. This file defines a test record; it does not execute tests.