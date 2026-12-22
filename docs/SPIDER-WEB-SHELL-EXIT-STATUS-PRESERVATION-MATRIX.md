# Shell Exit Status Preservation Matrix

Parent: PR #307 — Cross-Shell Verification Capture Notes

## Purpose
Record how an operator verifies that a shell wrapper preserves the verifier's process exit status.

| Shell / version | Invocation form | Direct exit status | Wrapper exit status | Pipeline used? | Evidence | Result |
|---|---|---|---|---|---|---|
| | NOT TESTED | | | | | NOT TESTED |

## Procedure
1. Record the shell and version.
2. Run a controlled success case and a controlled failure case.
3. Capture the verifier's direct exit status.
4. If a wrapper or pipeline is used, capture its resulting status separately.
5. Compare both values and retain the exact command and streams.
6. Mark untested shell/version combinations NOT TESTED.

## Interpretation
A wrapper that returns success after the verifier failed must not be used as evidence of verifier success. Do not infer behavior across shells or versions.

## Boundary
This matrix is a manual test record template, not an executable test harness. No commands are run by this document; no network, GPU, LOOP, or deployment is enabled.