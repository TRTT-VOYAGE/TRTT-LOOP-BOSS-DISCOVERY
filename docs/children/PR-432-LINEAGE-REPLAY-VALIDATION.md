# Lineage Replay Validation

Parent: PR #432 — Acceptance Gate Decision Record.

## Validation procedure
- [ ] Record the parent PR number, merged commit, and child identity.
- [ ] Resolve the parent artifact from the repository default branch.
- [ ] Verify the child references the exact parent and does not replace prior evidence.
- [ ] Recompute referenced content hashes where applicable.
- [ ] Record missing, inaccessible, or ambiguous references as NOT TESTED or BLOCKED.
- [ ] Preserve every failed replay as an append-only finding.

## Outcome
Use PASS / FAIL / NOT TESTED / BLOCKED. A successful replay validates linkage only; it does not prove source authenticity or operational readiness.
