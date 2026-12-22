# Verifier Breaking Change Impact Register

Parent: PR #309 — Verifier Result Compatibility and Change Policy

## Purpose
Track the potential impact of a proposed breaking change before implementation.

| Change ID | Proposed change | Affected fields/streams/exit codes | Known consumers | Migration needed | Evidence | Decision |
|---|---|---|---|---|---|---|
| | | | | | NOT TESTED | PENDING |

## Review sequence
1. Identify the exact old and proposed revisions.
2. Compare documented result fields, types, streams, and exit-code meanings.
3. Search known consumers at the stated repository revision.
4. Record consumers not inspected as NOT TESTED.
5. Define migration steps and compatibility window.
6. Add tests for both expected old and new behavior where feasible.
7. Obtain Owner review before merge or rollout.

## Decision labels
APPROVED, REJECTED, DEFERRED, or NOT TESTED. A decision is not evidence that a rollout occurred.

## Boundary
This register is a planning artifact. It does not change code, promise compatibility, or authorize deployment, network activity, GPU, LOOP, or secrets.