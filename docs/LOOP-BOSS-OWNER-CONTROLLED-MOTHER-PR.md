# TRTT LOOP BOSS — Owner-Controlled Mother PR Anchor

**Human Owner:** ABU TAHER  
**AI Collaborator:** DIAMOND KING ASSISTANT  
**Status:** PROPOSED — WAITING FOR OWNER REVIEW  
**Legacy architecture foundation:** [PR #281](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/281) (merged; immutable historical foundation)  
**Mother branch:** `mother/loop-boss-owner-controlled-anchor`  
**Target integration branch:** `main`

## 1. Purpose

This document establishes the persistent Mother PR / Child PR operating model for TRTT LOOP BOSS. The merged PR #281 remains the historical architecture foundation. This new Mother PR is its open, owner-controlled continuation and the single parent integration lane for future child work in this repository.

The Mother PR is a governance and integration anchor—not a claim that every connected repository, workflow, or runtime is already integrated.

## 2. Owner-only merge authority

- ABU TAHER is the sole Human Owner and the only person authorized by this project policy to merge the Mother PR into `main`.
- DIAMOND KING ASSISTANT may prepare, inspect, validate, and maintain child PRs under the approved scope.
- The assistant must never merge, auto-merge, queue, or otherwise merge this Mother PR.
- No child PR may change this authority, weaken its controls, or grant merge permissions.
- A child PR must not target `main`; it must target this Mother branch.
- The Mother PR remains open until the Human Owner personally decides otherwise.

**Enforcement truth:** repository metadata observed on 2026-12-22 reports both `main` and `mother/loop-boss-owner-controlled-anchor` as `protected: false`; the repository Rulesets API returned an empty list. The connected GitHub integration could not read the branch-protection endpoint (403), so no additional protection can be asserted. Therefore the Owner-only rule is currently a project policy, **not yet technically enforced**. Before relying on it as a hard GitHub control, the Owner must configure a repository ruleset/branch protection requiring an approving review from the designated Owner and restricting who may update/merge the Mother integration branch. Do not claim enforcement until the settings are independently verified.

## 3. Child PR lineage

Every child PR created under this operating model must:

1. Use a distinct, descriptive child branch created from the current Mother branch head.
2. Set its base branch to `mother/loop-boss-owner-controlled-anchor`, never `main`.
3. Link this Mother PR in its body and identify its parent node.
4. State the bounded change, files/areas affected, dependencies, risks, and rollback/recovery path.
5. Include evidence labels: `PASS`, `FAIL`, `NOT TESTED`, `TODO`, or `BLOCKED`.
6. Run and report checks against the exact child PR head SHA.
7. Preserve history; no force-push, branch deletion, silent overwrite, or unrelated cleanup.
8. Be merged into the Mother branch only after exact-head checks pass, the diff is reviewed, mergeability is confirmed, and repository policy permits it.

Child PRs may be parallel only when their changes are independent. Dependent work follows the Staircase: a prerequisite child must be integrated into the Mother branch and verified before its dependent child is based on the updated Mother head.

## 4. Mother PR lifecycle

- The Mother PR targets `main` and collects accepted child changes through its head branch.
- Child PRs target the Mother branch and, once accepted, update that branch; the Mother PR then presents the cumulative reviewable diff against `main`.
- The assistant may update the Mother PR description with evidence and child lineage, but must not merge it.
- Only ABU TAHER may merge the Mother PR, after reviewing the cumulative diff and confirming the repository's technical protection settings.
- If the Mother branch or PR becomes stale, reconcile by additive commits and preserve all existing history. Do not create competing Mother anchors without an explicit Owner decision.

## 5. Spider Web + Staircase admission contract

Each child must declare:
- `child_id` and stable branch name
- `parent_mother_pr` and `parent_branch`
- `work_item`, `scope`, and `acceptance_criteria`
- `depends_on` (zero or more child IDs)
- `source_evidence` (commit, issue, workflow, file, or decision reference)
- `risk_level` and `permission_boundary`
- `validation_status` and exact tested head SHA
- `merge_destination` = Mother branch

Spider Web relationships are evidence-backed. A README link or PR reference does not establish API, runtime, shared database, deployment, or production-data integration.

## 6. Safety and continuity

- Additive-only: preserve prior PRs, commits, branches, ledgers, and records.
- No secret values, private repository metadata, customer data, or sensitive identifiers in public artifacts.
- No autonomous production deployment, live publication, cross-repository writes, or permission expansion.
- Failed, partial, blocked, and no-change attempts remain visible with a reason and next safe action.
- Retries are bounded and idempotent; retry attempts do not count as new implementation progress.
- A missing or stale check is not PASS. A documentation statement is not runtime proof.
- Respect GitHub branch protection, required reviews, required checks, and repository permissions; never bypass them.

## 7. Initial status

| Gate | Status | Evidence / note |
|---|---|---|
| PR #281 historical foundation | PASS | Merged architecture PR; retained as immutable history |
| Current Mother branch created | PASS | `mother/loop-boss-owner-controlled-anchor` created from current `main` |
| Mother PR targets `main` | PASS | PR #285 is open against `main` |
| Child PR base convention documented | PASS | All child PRs must target Mother branch |
| Main branch protection | BLOCKED | GitHub branch metadata reported `protected: false` |\n| Mother branch protection | BLOCKED | Mother branch metadata reported `protected: false` |
| Repository rulesets | BLOCKED | Rulesets API returned an empty list |
| Owner-only merge technically enforced | BLOCKED | Owner must configure and verify ruleset/branch protection |
| Runtime child orchestration | NOT TESTED | This is a governance contract, not an active scheduler |
| Cross-repository integration | NOT TESTED | No runtime/API/data integration is asserted |

## 8. First child admission sequence

1. Reconcile Discovery's existing event ledger, operations-history ledger, GUP contract, and TheRules source-of-truth map.
2. Review and safely isolate any side-effecting workflow before proposing an event-ledger implementation.
3. Validate the event record schema and append/idempotency behavior with offline synthetic fixtures.
4. Add a read-only Discovery observer only after its contract and tests are reviewed.
5. Propose a bounded, versioned status envelope for Core.
6. Onboard CRM and Publishing independently under their own repository-local PRs and approvals.

Each item is a proposal until a child PR provides exact-head evidence. No child is pre-approved by this document.

---

**BISMILLAH FIRST. TRUTH ALWAYS. HUMILITY BEFORE ALLAH.**

**Human Owner:** ABU TAHER  
**AI Collaborator:** DIAMOND KING ASSISTANT  
**Owner review required. The Mother PR must never be merged by the assistant.**
