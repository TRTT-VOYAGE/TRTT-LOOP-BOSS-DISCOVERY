# JSON Consumer Negative Case Catalog

Parent: PR #308 — JSON Result Consumer Validation Checklist

## Purpose
Catalog negative cases that a consumer test suite should consider. These are test scenarios, not claims that current production code already handles them.

| Case | Synthetic input condition | Expected safe handling | Status |
|---|---|---|---|
| N-01 | Malformed JSON | Reject parse; preserve error | NOT TESTED |
| N-02 | Array or scalar root | Reject wrong root type | NOT TESTED |
| N-03 | Boolean represented as string | Reject type mismatch | NOT TESTED |
| N-04 | Required field absent | Report contract violation | NOT TESTED |
| N-05 | Duplicate artifact identity | Reject ambiguity | NOT TESTED |
| N-06 | Digest length/format invalid | Reject malformed digest | NOT TESTED |
| N-07 | Byte count negative or boolean | Reject invalid numeric type/value | NOT TESTED |
| N-08 | Partial stdout with non-zero exit | Treat process as failure | NOT TESTED |

## Test design rules
Use synthetic temporary inputs only. Each test must assert the exact failure classification and must not mutate source artifacts. Record runtime and test revision.

## Boundary
No claim is made that every case is implemented. No real user artifacts, secrets, network, crawler, GPU, LOOP, or deployment.