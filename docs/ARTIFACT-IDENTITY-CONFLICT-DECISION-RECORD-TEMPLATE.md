# Artifact Identity Conflict Decision Record Template

Parent: PR #392 — Artifact Identity Conflict Resolution Protocol

## Record identity
- Decision record ID:
- Created at (UTC):
- Recorder:
- Independent reviewer:
- Status: DRAFT / MATCHED / DISTINCT / CONFLICT / INSUFFICIENT EVIDENCE / BLOCKED

## Conflicting candidates
For each candidate, record:
- Repository:
- Canonical path:
- Commit SHA:
- Content digest and algorithm:
- Source timestamp (UTC):
- Evidence reference:
- Retrieval status: VERIFIED / NOT TESTED / FAILED

## Comparison
- Identifier comparison:
- Content comparison:
- Provenance comparison:
- Known gaps:
- Why the evidence is sufficient or insufficient:

## Decision
- Outcome:
- Rationale:
- Reviewer finding:
- Unresolved questions:
- Follow-up record or corrective PR:

## Append-only history
- Prior record references:
- Supersedes (reference only; never erase):
- Correction/addendum references:

## Integrity boundary
This template records a decision; it does not rename, overwrite, move, or delete source artifacts. A digest supports byte comparison but does not authenticate the producer or prove source freshness. Missing evidence must remain NOT TESTED or INSUFFICIENT EVIDENCE, never be inferred as PASS.
