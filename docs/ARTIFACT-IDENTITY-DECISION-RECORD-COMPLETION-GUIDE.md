# Artifact Identity Decision Record Completion Guide

Parent: PR #397 — Artifact Identity Conflict Decision Record Template

## Required completion sequence
1. Assign a unique decision-record ID and UTC creation timestamp.
2. Copy each candidate's original repository, path, commit, digest, timestamp, and evidence reference without normalizing away differences.
3. Retrieve each source independently where permitted; record retrieval outcome and tool/version.
4. Recompute content digests from retrieved bytes when byte comparison is required.
5. Compare repository, path, commit, digest, provenance, and timestamp as separate dimensions.
6. Select only a defined decision state: MATCHED, DISTINCT, CONFLICT, INSUFFICIENT EVIDENCE, or BLOCKED.
7. Record rationale, reviewer, unresolved questions, and follow-up references.
8. Append corrections as new records; never edit away the prior decision.

## Minimum evidence rules
- A missing field is UNKNOWN, not a match.
- A failed retrieval is FAILED, not PASS.
- Equal paths do not prove equal content or identity.
- Equal digests support byte equality only for the bytes actually hashed.
- A digest alone does not authenticate a producer or establish freshness.
- Contradictory claims for the same immutable identity require CONFLICT or escalation.

## Review checklist
- [ ] Both original candidates are preserved.
- [ ] Every comparison has a cited evidence reference.
- [ ] Unperformed checks are marked NOT TESTED.
- [ ] The decision state follows the evidence.
- [ ] Reviewer and timestamp are recorded.
- [ ] Corrections link to, rather than replace, prior records.

## Boundary
This guide defines documentation practice only. It does not authorize mutation, relocation, renaming, or deletion of source artifacts.
