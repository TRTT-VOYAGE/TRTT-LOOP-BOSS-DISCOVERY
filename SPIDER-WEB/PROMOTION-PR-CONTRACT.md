# Promotion PR Contract — Paired Ideas and Evidence Gate

**Policy source:** [TheRules PR #272 — Compounding Promotion PR Commitment](https://github.com/TRTT-VOYAGE/TheRules/pull/272)  
**Implementation:** `tools/promotion_pr_contract.py`  
**Status:** Local structural CI guard; it does not approve, merge, or authorize a task.

## Required PR description

Every Promotion PR in this repository must contain exactly one of each section:

1. `## Owner idea` — the specific idea supplied or clearly authorized by ABU TAHER.
2. `## DIAMOND KING idea` — a distinct, independently useful improvement proposed by the assistant.
3. `## Repository and task` — the exact repository and one coherent task.
4. `## Acceptance criteria` — concrete, reviewable outcomes.
5. `## Evidence and validation` — honest PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED / TODO status, including exact-head verification.

The two idea sections must be non-empty and materially distinct. The repository/task section must identify the exact target repository. Acceptance criteria must contain at least one list item. Evidence must explicitly identify the exact-head verification boundary.

## Enforcement

The pull-request quality workflow passes the PR body through the local validator using environment variables. The validator:

- reads only the PR body and expected repository name;
- makes no network requests and performs no GitHub mutations;
- rejects missing or duplicate sections, placeholders, identical ideas, repository mismatch, empty criteria, and missing evidence status;
- fails closed with a non-zero exit code and actionable error messages.

The existing quality workflow remains responsible for source compilation, unit tests, schema/public-boundary checks, and exact-head verification. This new check does not replace those controls.

## Limits

A structurally valid PR description is not proof that its claims are true. It does not establish a successful test, review approval, permission, mergeability, dependency, deployment, or runtime result. GitHub branch protection and required human reviews remain authoritative. The validator does not self-approve or merge PRs.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
