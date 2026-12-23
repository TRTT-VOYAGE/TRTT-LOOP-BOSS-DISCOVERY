# Shell Stream Encoding Contract

Parent: PR #335 — Shell Capture Reproducibility Record

## Purpose
Record the encoding assumptions required to reproduce captured stdout and stderr.

## Required metadata
| Field | Requirement |
|---|---|
| Encoding | Explicit label or UNKNOWN |
| Locale | Exact locale or NOT RECORDED |
| Newline convention | LF, CRLF, mixed, or UNKNOWN |
| Binary content | State whether stream is text or bytes |
| Decode errors | Record strict/replacement behavior |
| Capture tool revision | Exact commit/version |

## Acceptance rules
- Preserve original bytes when byte fidelity matters.
- Never silently normalize line endings before hashing.
- Distinguish decoding failure from process failure.
- Mark missing environment metadata NOT TESTED.

## Boundary
Documentation only; no shell process is executed.