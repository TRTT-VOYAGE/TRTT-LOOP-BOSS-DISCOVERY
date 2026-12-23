# T-35 — Direct-to-Main Write Incident Record

- Observed: 2026-12-23.
- Severity: process-control deviation; no destructive action.
- Affected repository: TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY.
- Affected path: `SPIDER-WEB/T-34-CURRENT-FLEET-MERGE-STATUS-20261223.md`.
- Main-branch commit: `3ced5032d6bbf90a8b05139e0e3f47c2c403079d`.

## What happened

A branch was created for the T-34 status record, but the subsequent create-file request omitted its explicit `branch` argument. The GitHub Contents API therefore wrote the new file to the repository default branch (`main`). A subsequent pull-request creation attempt correctly failed with HTTP 422 because there were no commits between the branch and main.

## Impact

- One new append-only Markdown file was added directly to main.
- The file contains a factual fleet status snapshot and merge evidence; it does not change application code, secrets, workflows, permissions, deployments, or runtime settings.
- No existing file was overwritten.
- No PR was deleted or closed.
- No branch was deleted.
- No runtime action was enabled.

## Containment and correction

- The exact file and commit were fetched from main and verified.
- The direct-main commit is preserved; no reset, force-push, revert, or deletion was attempted.
- This incident is recorded in a separate PR for Owner-visible review.
- Future GitHub file writes must pass an explicit existing feature branch in the `branch` argument, followed by PR verification before any further action.

## Status

- Incident occurrence: **CONFIRMED**.
- File presence on main: **VERIFIED**.
- Destructive impact: **NOT OBSERVED**.
- Process compliance: **FAIL** for this write.
- Follow-up incident record: **OPEN PR / OWNER REVIEW**.
