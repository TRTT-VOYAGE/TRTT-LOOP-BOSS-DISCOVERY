# Verifier Migration Readiness Gate

Parent: PR #321 — Verifier Consumer Migration Runbook

## Readiness checks
- [ ] Breaking change approved by Owner.
- [ ] Consumer inventory is current and scoped.
- [ ] Migration PR exists for each affected consumer.
- [ ] Contract tests cover old and new behavior.
- [ ] Test fixtures and outputs are preserved.
- [ ] Rollback criteria are explicit.
- [ ] Deployment authorization is separate and explicit.

## Gate outcome
READY / NOT READY / BLOCKED — include exact evidence references.

## Boundary
READY means prerequisites are documented, not that migration or deployment occurred.