# JSON Consumer Error Remediation Matrix

Parent: PR #339 — JSON Consumer Error Taxonomy

## Purpose
Map each error category to a safe next action without encouraging blind retries.

| Category | Suggested response | Retry policy |
|---|---|---|
| Parse | Correct the serialized input | No automatic retry |
| Schema | Correct field names/types | No automatic retry |
| Policy | Review the rejected operation | No automatic retry |
| I/O transient | Check availability and permissions | Bounded retry only if idempotent |
| I/O permanent | Correct path or access configuration | No automatic retry |
| Internal | Preserve correlation ID and report | Retry only under explicit policy |

## Consumer safeguards
- Never echo secret-bearing payloads into logs.
- Bound retries and apply backoff only to idempotent operations.
- Preserve the original error code for diagnostics.
- Mark unclassified cases UNKNOWN; do not infer.

## Boundary
Guidance only; no consumer code or runtime behavior is changed.