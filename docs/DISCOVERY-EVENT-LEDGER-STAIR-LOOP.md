# Discovery Event → Ledger → Stair Loop

**Status:** implementation branch prepared; validation NOT TESTED.  
**Owner:** ABU TAHER · **AI collaborator:** DIAMOND KING

## Scope

This first Discovery-local slice adds a versioned event record, idempotent append contract, predecessor digest chain, and Stair/Spider-Web references. It reuses the existing repository evidence validators and does not create a second repository inventory or replace the existing evidence ledger.

## Contract

- Every attempt has a distinct `attempt_id`; repeated delivery of the same `idempotency_key` is a no-op.
- A new record links to the previous record digest. Verification recomputes every digest and checks the predecessor chain.
- Corrections and recovery attempts are new events; existing records are never rewritten by this module.
- Progress values are optional and require a named metric. No progress percentage is manufactured.
- Public-lane records accept only an owner/repository-shaped source identity; this shape check does not independently verify visibility.
- The JSONL helper appends locally after verifying the existing chain. Callers must serialize concurrent writers.

## Safety boundary

Offline/local only: no network, GitHub API, workflow dispatch, cross-repository write, secret access, crawler, deployment, production integration, or automatic status promotion. A SHA-256 chain is tamper-evident only when independently re-verified; it is not immutable storage or authenticated provenance.

## Evidence

- Source implementation and tests added: **PASS** (present in this branch; not execution-tested).
- Automated tests: **NOT TESTED**.
- GitHub Actions / PR validation: **NOT RUN** (no PR opened because existing PR workflows include privileged side effects).
- Runtime adoption and scheduled/event-driven execution: **PROPOSED / NOT IMPLEMENTED**.

## Next safe step

Review the workflow trigger/permission boundary and obtain an exact, safe validation path before opening a PR. CRM and Publishing remain independent build nodes; this change does not write to them.
