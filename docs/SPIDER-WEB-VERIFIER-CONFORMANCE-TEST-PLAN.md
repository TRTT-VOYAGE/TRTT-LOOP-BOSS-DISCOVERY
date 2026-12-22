# Verifier Contract Conformance Test Plan

Parent: PR #315 — Verifier Contract Conformance Review

## Test dimensions
- Valid evidence document.
- Nested evidence object where documented.
- Invalid root type.
- Missing artifact.
- Modified artifact bytes.
- Path substitution.
- Invalid timestamp.
- Independent digest and byte-count recomputation.
- Stable exit-code and stream behavior.

## Test record
For each case record fixture ID, verifier revision, command, expected result, observed result, stdout/stderr references, exit code, and reviewer.

## Isolation
Use temporary synthetic files. Never overwrite source fixtures. Clean up only test-created temporary data within the test's own scope.

## Outcome
Report PASS/FAIL/NOT TESTED/BLOCKED per case. Do not generalize a subset of passing cases into full conformance.

## Boundary
This plan does not assert that all cases are implemented or run.