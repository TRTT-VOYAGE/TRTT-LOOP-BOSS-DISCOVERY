# T-41 Discovery Hub — 10-Repository Batch Loop Implementation Plan

**Document ID:** `TRTT-DH-T41-BATCH-LOOP-001`  
**Owner:** ABU TAHER — TRTT-VOYAGE  
**Status:** PROPOSAL — OWNER REVIEW AND MERGE REQUIRED  
**Parent policy:** [TheRules T-41 Machine Operating Policy](https://github.com/TRTT-VOYAGE/TheRules/blob/main/docs/governance/T-41-MACHINE-OPERATING-POLICY.md)

## 1. Objective

Extend the Discovery Hub's existing GUP and Spider Web architecture toward a controlled, evidence-backed repository batch workflow. This PR records the implementation contract only. It does not claim that GUP is already a live GitHub operator.

The current `control_plane/gup.py` is a deterministic, public-only `PLAN_ONLY` controller. It performs no network or GitHub API calls, creates no branches, commits or PRs, does not dispatch workflows, and cannot merge or deploy. It validates caller-supplied assertions; it does not independently verify source URLs or repository evidence. Those limits remain in force until a separately reviewed implementation changes them.

## 2. Portfolio lanes

The Discovery Hub must maintain three distinct public reporting lanes:

1. **First-party roots:** Owner-designated first-party repositories, with canonical repository identity and ownership/provenance evidence. The Owner-stated 104 target is not a verified count until reconciled.
2. **Forks:** separately identified through GitHub fork metadata and upstream parent identity. Preserve upstream owner, author, copyright, license, attribution, and history. No upstream notices may be removed or replaced.
3. **Other / unresolved:** repositories that are neither verified first-party roots nor verified forks, including unknown provenance. Keep this lane separate; unresolved records remain blocked from first-party treatment.

Private safety repositories are outside the public inventory and all public Spider Web outputs. Do not enumerate, query, name, or expose private repositories or their metadata from this public control plane. If aggregate private-lane reporting is authorized, disclose aggregate counts only; otherwise omit even the aggregate.

## 3. Batch contract

- Batch size is **1–10 repositories**; the normal target is 10.
- Every batch has a stable ID, an ordered target list, a source inventory snapshot, and a dependency plan.
- A repository may enter a batch only after its identity, visibility, fork status, provenance, license, and default branch are verified.
- Process one repository at a time within the batch. Do not start a dependent Child PR until the parent change has passed its required checks and reached the authorized merge state.
- A batch is **PASS** only when every included repository has a complete evidence record and all required gates pass. Otherwise report **PARTIAL**, **BLOCKED**, or **FAIL** with per-repository detail.
- The next batch is not eligible until the current batch ledger is reconciled and the Owner's required review/delegation gate is satisfied.

## 4. Spider Web data model additions

The implementation should represent:

- `batch_id`, `batch_sequence`, and `batch_size`;
- canonical `repository_full_name`, repository ID, visibility, default branch, and inspected head SHA;
- `portfolio_lane`: `FIRST_PARTY`, `FORK`, or `OTHER_UNRESOLVED`;
- `fork_parent` and provenance evidence where the repository is a fork;
- license identifier and evidence pointer, with `UNKNOWN` as a blocking state;
- dependency IDs and evidence-backed relationship type;
- feature branch, PR number/URL, PR head SHA, and check summary;
- Owner review/approval reference and exact merge-delegation reference where applicable;
- merge actor, timestamp, merge SHA, and post-merge read-back;
- per-target status and batch status.

Do not store secrets, tokens, private repository names, private metadata, or private source content in this public registry.

## 5. Required lifecycle

`INVENTORY → CLASSIFY → ADMIT → PLAN → BUILD → CHECK → OPEN PR → OWNER REVIEW → EXACT MERGE DELEGATION (IF USED) → MERGE → READ-BACK → CHILD PR`

The lifecycle must be fail-closed. A missing required check, missing review, changed approved head SHA, conflict, unknown license, unverified provenance, or privacy issue blocks that target. The controller must never merge or self-approve merely because a trigger fired.

## 6. GUP evolution gates

GUP may evolve beyond `PLAN_ONLY` only through separate, small PRs that:

1. add independently testable inventory and evidence adapters;
2. preserve public-only scope and exclude private repositories;
3. introduce explicit, allowlisted write capabilities rather than a general-purpose token path;
4. bind each write to an Owner-authorized task, exact repository, exact branch, exact file/path scope, and idempotency key;
5. separate PR creation from merge and deployment;
6. enforce the Owner review and finite exact-PR merge-delegation contract from TheRules;
7. include offline synthetic tests, negative tests, read-back evidence, and permission-denial tests;
8. document what remains `NOT TESTED`.

No live crawler, token use, workflow dispatch, cross-repository write, merge, or deployment is enabled by this documentation PR.

## 7. First-party Batch 1 admission gate

The first batch must contain ten verified first-party repositories selected from the Owner's 104-root inventory. Do not invent the ten names or infer them from old numbered work-item labels. Reconcile against current GitHub repository metadata and the Owner's canonical inventory; record the source snapshot and evidence before admission.

The 365-public / 2-private / 367-total portfolio statement remains an Owner-provided target until a current, authorized inventory proves the split. The public controller must not inspect the private lane to prove the public count.

## 8. Acceptance criteria for this PR

- [x] Existing GUP `PLAN_ONLY` and no-write boundary read from source.
- [x] Three portfolio lanes and fork provenance protections specified.
- [x] Private safety exclusion specified without publishing private identifiers.
- [x] Batch size, sequencing, and fail-closed completion criteria specified.
- [x] Owner review and exact finite merge-delegation gate preserved.
- [ ] Machine-readable batch schema and validator implemented — follow-up Child PR.
- [ ] First-party inventory reconciled and ten Batch 1 targets admitted — follow-up read-only evidence task.
- [ ] GUP inventory/evidence adapter implemented and tested — follow-up Child PR.
- [ ] Runtime GitHub write integration — NOT IMPLEMENTED; requires separate authorization and security review.

## 9. Verification and limits

- **PASS (source inspection):** current `control_plane/gup.py` is `PLAN_ONLY`; its execution policy disables network, GitHub API, branch/commit/PR creation, workflow dispatch, cross-repository writes, auto-merge, and deployment.
- **PASS (policy design):** this document keeps first-party, fork, and unresolved lanes separate and protects upstream attribution.
- **NOT TESTED:** no code or workflow is executed by this documentation-only PR.
- **NOT VERIFIED:** current full 367-repository inventory, the 104 first-party identities, and the 365-public / 2-private split.
- **NOT IMPLEMENTED:** live GUP scheduling, GitHub write integration, automatic Child PR creation, and autonomous merge.

**Requested Owner action:** review and merge this implementation-plan PR only if the boundaries and plan are approved. This PR does not grant the AI new permissions by itself.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
