# Verifier Contract Conformance Review

Parent: PR #306 — Verifier Output Schema Stability Contract

## Review objective
Determine whether a specific verifier revision conforms to its documented consumer contract.

## Required review evidence
- Verifier repository commit SHA.
- Exact source and test paths reviewed.
- Documented contract revision.
- Captured stdout, stderr, and process exit status from a controlled local test.
- Positive and negative test results.
- Reviewer and UTC review timestamp.

## Conformance checklist
- [ ] JSON syntax and top-level shape checked.
- [ ] Required field types checked without coercion.
- [ ] Unknown-field behavior checked.
- [ ] Missing-field behavior checked.
- [ ] Exit-code and stream behavior checked.
- [ ] Examples labelled as observed or illustrative.
- [ ] Deviations recorded with exact evidence.

## Outcome
Use PASS only for the tested revision and listed cases. Use FAIL for demonstrated contradiction, NOT TESTED for absent evidence, and BLOCKED when execution cannot be completed.

## Boundary
A conformance review is revision-specific. It does not establish producer authenticity, source truth, immutable retention, or live execution.