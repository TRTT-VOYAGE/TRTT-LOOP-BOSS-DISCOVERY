# Shell Wrapper Exit-Code Mapping Contract

Parent: PR #334 — Shell Wrapper Exit-Code Risk Register

## Purpose
Define a reviewable mapping between wrapper outcomes and process exit codes without executing commands or changing runtime behavior.

## Contract table
| Outcome | Expected code | Evidence required | Status |
|---|---:|---|---|
| Wrapper completed successfully | 0 | Captured process result | TODO |
| Input or invocation invalid | Non-zero | Reproduction and stderr | TODO |
| Child process failed | Preserve or map explicitly | Child status and mapping rule | TODO |
| Wrapper internal error | Non-zero | Error classification | TODO |
| Interrupted execution | Platform-specific, documented | Signal/interruption evidence | TODO |

## Review requirements
- Document the exact wrapper and platform before asserting a code.
- Distinguish wrapper failure from child-process failure.
- Never infer success from empty stderr or a generated report.
- Add tests before treating any row as PASS.

## Boundary
This is a documentation contract only. It does not execute shell commands or alter runtime behavior.