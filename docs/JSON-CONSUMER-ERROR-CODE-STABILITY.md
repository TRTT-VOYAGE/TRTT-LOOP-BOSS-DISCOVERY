# JSON Consumer Error-Code Stability Contract

Parent: PR #339 — JSON Consumer Error Taxonomy

## Purpose
Define compatibility expectations for machine-readable consumer error codes.

## Contract
| Field | Rule |
|---|---|
| code | Stable, documented identifier |
| category | Parse, schema, policy, I/O, or internal |
| message | Human-readable; not parsed by clients |
| retryable | Explicit boolean where meaningful |
| context | Sanitized, bounded metadata only |
| version | Contract version |

## Compatibility rules
- Do not repurpose an existing code for a different failure.
- Add new codes rather than changing established semantics.
- Avoid secrets, raw payloads and filesystem-sensitive details in messages.
- Treat unknown codes as generic failures in consumers.

## Status
Implementation compatibility is NOT TESTED until consumer suites verify it.