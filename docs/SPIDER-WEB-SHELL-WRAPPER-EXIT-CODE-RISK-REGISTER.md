# Shell Wrapper Exit-Code Risk Register

Parent: PR #316 — Shell Exit Status Preservation Matrix

## Purpose
Track wrapper patterns that may obscure the verifier's actual exit status.

| Pattern | Potential risk | Required control | Test evidence | Status |
|---|---|---|---|---|
| Pipeline | Last command status may mask verifier status | Explicit pipeline status handling | NOT TESTED | NOT TESTED |
| Subshell | Status may not propagate as expected | Capture and assert child status | NOT TESTED | NOT TESTED |
| Background job | Parent may finish before child result | Explicit wait and status capture | NOT TESTED | NOT TESTED |
| Error suppression | Failure may be ignored | Preserve and inspect exit code | NOT TESTED | NOT TESTED |
| Output parser | Parse success may mask process failure | Check process status first | NOT TESTED | NOT TESTED |

## Handling
Test each pattern under the exact shell/version used. Do not generalize results to other environments.

## Boundary
This is a risk register, not shell-specific implementation advice or an executed test report.