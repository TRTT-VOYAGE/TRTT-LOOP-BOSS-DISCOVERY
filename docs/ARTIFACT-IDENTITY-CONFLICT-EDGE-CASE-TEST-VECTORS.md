# Artifact Identity Conflict Edge-Case Test Vectors

Parent: PR #398 — Artifact Identity Conflict Resolution Test Vectors

All fixtures below are synthetic and intended for reviewer training.

## Vector F — Same digest, different repositories
- Candidate A: repo=sample/alpha, path=docs/x.md, digest=sha256:cccc
- Candidate B: repo=sample/beta, path=docs/x.md, digest=sha256:cccc
- Expected: DISTINCT artifacts with equal content bytes, unless a separate provenance claim is under review.
- Reason: Content equality does not imply shared repository identity.

## Vector G — Same path and digest, different timestamps
- Candidate A: repo=sample/repo, path=docs/x.md, digest=sha256:cccc, timestamp=2026-01-01T00:00:00Z
- Candidate B: repo=sample/repo, path=docs/x.md, digest=sha256:cccc, timestamp=2026-01-02T00:00:00Z
- Expected: MATCHED content with a timestamp discrepancy requiring provenance review.
- Reason: Record content and provenance conclusions separately.

## Vector H — Abbreviated commit collision
- Candidate A: commit prefix=abc1234, full SHA unavailable
- Candidate B: commit prefix=abc1234, full SHA unavailable
- Expected: INSUFFICIENT EVIDENCE.
- Reason: Abbreviated identifiers are not sufficient to establish exact commit identity.

## Vector I — Case or path normalization ambiguity
- Candidate A: path=Docs/Guide.md
- Candidate B: path=docs/guide.md
- Expected: INSUFFICIENT EVIDENCE until repository filesystem semantics and canonical path evidence are checked.
- Reason: Do not assume case sensitivity or normalization rules.

## Vector J — Source changes during retrieval
- Candidate A: metadata captured at T1
- Candidate B: bytes retrieved at T2 with a different commit reference
- Expected: BLOCKED or CONFLICT pending a consistent snapshot.
- Reason: Metadata and content must refer to the same captured revision.

## Assertions
- Keep content identity, repository identity, and provenance as separate conclusions.
- Never resolve uncertainty by choosing the newest or most convenient record without a stated policy.
- Preserve all source references and failed retrieval attempts.
- Synthetic fixtures are not production evidence.
