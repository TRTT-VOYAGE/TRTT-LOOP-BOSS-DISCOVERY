# Breaking Change Consumer Inventory

Parent: PR #320 — Verifier Breaking Change Impact Register

| Consumer | Repository/path | Revision inspected | Fields consumed | Failure mode | Migration owner | Status |
|---|---|---|---|---|---|---|
| | | | | | | NOT TESTED |

## Inventory procedure
1. Search the defined repositories and paths at pinned revisions.
2. Record search scope and limitations.
3. Identify direct and indirect consumers.
4. Record inaccessible or unsearched repositories as NOT TESTED.
5. Link consumer-specific migration work.
6. Re-run the inventory before approving a breaking change.

## Boundary
An inventory is only as complete as its documented search scope. It does not establish that no other consumers exist.