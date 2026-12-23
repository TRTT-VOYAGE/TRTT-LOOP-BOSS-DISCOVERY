# Artifact Identity Conflict Resolution Test Vectors

Parent: PR #392 — Artifact Identity Conflict Resolution Protocol

## Purpose
Provide deterministic, synthetic examples for reviewing the conflict-resolution states. These vectors are documentation fixtures, not production evidence.

## Vector A — Same immutable identity
- Candidate A: repo=sample/repo, path=docs/a.md, commit=1111111, digest=sha256:aaaa, timestamp=2026-01-01T00:00:00Z
- Candidate B: repo=sample/repo, path=docs/a.md, commit=1111111, digest=sha256:aaaa, timestamp=2026-01-01T00:00:00Z
- Expected: MATCHED
- Reason: All supplied identity and content fields agree.

## Vector B — Same path, different commit and digest
- Candidate A: repo=sample/repo, path=docs/a.md, commit=1111111, digest=sha256:aaaa
- Candidate B: repo=sample/repo, path=docs/a.md, commit=2222222, digest=sha256:bbbb
- Expected: DISTINCT unless independent evidence establishes a conflict in the source records.
- Reason: A shared path alone does not establish artifact identity.

## Vector C — Same commit, different path
- Candidate A: repo=sample/repo, path=docs/a.md, commit=1111111, digest=sha256:aaaa
- Candidate B: repo=sample/repo, path=docs/b.md, commit=1111111, digest=sha256:bbbb
- Expected: DISTINCT
- Reason: Commit equality does not erase path-level distinction.

## Vector D — Identifier collision with contradictory content
- Candidate A: repo=sample/repo, path=docs/a.md, commit=1111111, digest=sha256:aaaa
- Candidate B: repo=sample/repo, path=docs/a.md, commit=1111111, digest=sha256:bbbb
- Expected: CONFLICT
- Reason: Same claimed immutable identity with contradictory digest requires investigation; do not select a winner by guess.

## Vector E — Missing digest and unavailable source
- Candidate A: repo=sample/repo, path=docs/a.md, commit=1111111, digest=NOT PROVIDED
- Candidate B: source retrieval=FAILED
- Expected: INSUFFICIENT EVIDENCE or BLOCKED
- Reason: Missing or inaccessible evidence cannot be treated as a match.

## Review assertions
- Preserve both candidates and their original references.
- Never overwrite or delete either record during reconciliation.
- Record the comparison method and tool/version where applicable.
- A digest proves byte equality only when independently recomputed from retrieved bytes; it does not authenticate who produced the artifact.
- Mark every unperformed check NOT TESTED.

## Scope
All examples are synthetic. No network access, crawler, secrets, GPU, LOOP activation, deployment, or live repository mutation is performed by these vectors.
