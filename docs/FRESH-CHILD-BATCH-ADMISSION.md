# Fresh Child Batch Admission — Staircase Contract

## Dependency

This child depends on the merged Golden Child controller retirement: [PR #283](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/283).

## Purpose

Define a clean admission boundary for new Spider Web child-PR batches. The retired T-26 manifest remains historical evidence and is not reused.

## Contract

A new batch must be:

- explicitly Owner-authorized and linked to a public GitHub PR or issue;
- bound to the exact runtime `owner/repository` identity;
- active only within a timezone-aware authorization window;
- limited to `main` and squash merges;
- free of private repository data;
- bounded to 1–25 PR entries, each pinned to a unique branch and exact 40-character head SHA;
- guarded by the three existing required workflow names;
- explicitly merge-authorized while force-push, branch deletion, cross-repository writes and deployment remain prohibited.

## Implementation boundary

The Python validator is pure and offline. It does not call GitHub, create PRs, publish statuses, dispatch workflows or merge anything. The JSON Schema describes the same structural contract. A later execution child may consume only a validated manifest and must independently re-check live PR identity, current base, exact head, mergeability and all required evidence.

## Evidence labels

- Implemented: validator and schema.
- Tested: deterministic standard-library unit tests.
- Not implemented: live GitHub execution, automatic batch creation, or background processing.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMILITY BEFORE ALLAH.**
