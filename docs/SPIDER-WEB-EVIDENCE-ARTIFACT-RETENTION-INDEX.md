# Evidence Artifact Retention Index

Parent: PR #304 — Evidence Review Record Template

## Purpose
Provide an index format for locating the files referenced by an evidence review without confusing an index with the evidence itself.

## Recommended index fields
| Field | Meaning |
|---|---|
| Record ID | Unique review record identifier |
| Artifact role | Registry, JSON snapshot, HTML snapshot, stdout, stderr, or exit status |
| Original path | Exact path at capture time |
| SHA-256 | Digest recorded at capture time, if computed |
| Byte count | Observed byte count, if recorded |
| Capture time | UTC timestamp, if known |
| Source commit | Repository commit associated with the capture |
| Retention location | Governed location where the original is held |
| Access note | Relevant access or custody restriction |

## Handling rules
- Preserve original bytes; analyze copies where possible.
- Never replace an artifact under an existing record ID.
- Add a new index row for a new capture or corrected artifact.
- Mark unavailable artifacts NOT TESTED; do not fabricate hashes or paths.
- Keep retention policy and access controls separate from digest verification.

## Limitation
An index does not prove that a file remains available, unmodified, or authentic. Immutable retention must be independently provided and audited.

## Boundary
This document creates no storage, retention service, access policy, or automated upload. No secrets, network, GPU, LOOP, or deployment.