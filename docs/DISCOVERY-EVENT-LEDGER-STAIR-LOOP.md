# Discovery Event → Ledger → Stair Loop

**Status:** Golden Child proposal; exact-head CI pending.  
**Owner:** ABU TAHER · **AI collaborator:** DIAMOND KING ASSISTANT  
**Parent:** Mother PR #285  
**Implementation boundary:** offline/local only.

## Purpose

Add a Discovery-local event record, idempotent append contract, predecessor digest chain, and Spider Web / Stair references. This does not create a second repository inventory or replace existing evidence ledgers.

## Contract

- Every attempt has a distinct `attempt_id`; repeated delivery of the same `idempotency_key` is a no-op.
- A new record links to the previous record digest. Verification recomputes every digest and checks the predecessor chain.
- Corrections and recovery attempts are new events; existing records are never rewritten by this module.
- Progress values are optional and require a named metric. No progress percentage is manufactured.
- Public-lane records accept only an owner/repository-shaped source identity; this shape check does not independently verify visibility.
- The JSONL helper appends locally after verifying the existing chain. Callers must serialize concurrent writers.

## Safety boundary

No network, GitHub API, workflow dispatch, cross-repository write, secret access, crawler, deployment, production integration, or automatic status promotion. A SHA-256 chain is tamper-evident only when independently re-verified; it is not immutable storage or authenticated provenance.

## CI base-identity contract

The merge-candidate SHA guard must compare the first merge parent with the pull request's actual target-branch SHA, not assume `main`. The workflow resolves the live PR base SHA from GitHub metadata and fetches that exact commit before comparison; it never silently accepts a stale merge ref. If the target branch advances, a refreshed PR merge candidate is required. The second parent remains pinned to the exact PR head SHA.

## Evidence

- Source implementation, schema, tests and documentation committed: **PASS**.
- Automated tests and exact-head GitHub Actions: **PENDING / NOT TESTED** until this PR's workflows complete.
- Runtime adoption and scheduled/event-driven execution: **PROPOSED / NOT IMPLEMENTED**.

## Workflow isolation

The legacy branch `build/event-ledger-stair-loop-20261222` also contained a privileged cross-repository repository-creation workflow using `TRTT_GITHUB_TOKEN`. That workflow is deliberately excluded from this Golden Child PR. No secret, workflow dispatch, external repository write, or production side effect is introduced here.

## Next gate

Exact-head compile, unit tests, schema/public-boundary validation and Bandit must pass before this Child PR can be considered for merge into the Mother branch. The Mother PR remains under Owner control.
