# Verifier Consumer Migration Runbook

Parent: PR #309 — Verifier Result Compatibility and Change Policy

## Preconditions
- Breaking change proposal reviewed and accepted by the Owner.
- Old and new verifier revisions identified.
- Consumer inventory and affected fields documented.
- Test fixtures and rollback criteria prepared.
- No production rollout is implied by this runbook.

## Migration sequence
1. Freeze a read-only copy of current consumer inputs and test fixtures.
2. Update one consumer in an isolated branch.
3. Run its unit and contract tests against the new verifier result shape.
4. Compare old/new outputs and preserve both.
5. Record any unsupported consumer as BLOCKED.
6. Submit a separate PR with evidence and migration notes.
7. Wait for required checks and Owner review.
8. Treat rollout as a separate, explicitly authorized operation.

## Rollback
If contract tests fail, stop the migration branch and preserve the failure evidence. Do not silently restore or rewrite historical records; create a corrective PR.

## Boundary
This is a manual planning runbook only. It does not run migration commands or authorize deployment, secrets, network, GPU, or LOOP.