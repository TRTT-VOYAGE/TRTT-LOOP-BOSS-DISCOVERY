# Spider Web Staircase — Graph and Ledger Reference Integrity

**Child:** `spider-web-staircase-reference-integrity`  
**Parent:** Mother PR #285 — Owner-Controlled LOOP BOSS + Spider Web Child Integration  
**Previous staircase increment:** Golden Child PR #286 — Discovery Event → Ledger → Stair Loop (merged)  
**Execution mode:** Offline / PLAN_ONLY  
**Status:** Proposed implementation; exact-head CI and Owner review pending.

## Purpose

Connect the existing public Spider Web graph to the append-only Discovery event ledger without creating a second registry, graph engine, or event store.

The validator checks that each event's source repository and node references exist in the supplied graph, edge references point to graph edge IDs, the graph fingerprint is intact, and event/stair parents refer only to earlier ledger entries.

## Staircase rules

1. The event ledger's predecessor digest chain must verify before lineage is evaluated.
2. A child event may reference only an earlier event as its `parent_event_id`.
3. A child stair may reference only a stair already encountered in the ordered ledger.
4. A stair's parent cannot change across later events.
5. Every event source repository and every `node_ref` must resolve to a graph node.
6. Every `edge_ref` must resolve to a graph `edge_id`.
7. A graph fingerprint mismatch or unknown reference fails closed.

## Boundaries

- Consumes caller-supplied graph and event objects only.
- Does not fetch GitHub data, crawl repositories, write files, dispatch workflows, access secrets, change PRs, or merge.
- Does not authenticate source repositories or prove that a documented edge is a runtime dependency.
- A successful result means **structural references are consistent for review**, not that the Spider Web is live or operational.
- No GPU System or LOOP activation is included.

## Evidence plan

- Unit tests cover valid parent chains, unknown node references, missing parent stairs, and graph fingerprint tampering.
- Full repository test suite, schema validation, public-boundary checks, and exact-head GitHub Actions remain **NOT TESTED** until the PR's workflows complete.
- This Child PR is intended to be one immutable commit. Any repair requiring another commit must be a separate successor PR, preserving this PR's original head and evidence.
