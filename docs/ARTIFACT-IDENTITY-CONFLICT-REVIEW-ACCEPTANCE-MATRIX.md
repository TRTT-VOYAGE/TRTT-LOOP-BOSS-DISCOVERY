# Artifact Identity Conflict Review Acceptance Matrix

Parent: PR #398 — Artifact Identity Conflict Resolution Test Vectors

| Review dimension | Evidence required | Accept when | Otherwise |
|---|---|---|---|
| Repository identity | Canonical repository reference | Exact repository is established | INSUFFICIENT EVIDENCE |
| Path identity | Original path and repository semantics | Path comparison is unambiguous | BLOCKED |
| Commit identity | Full immutable commit SHA | Exact revision is established | INSUFFICIENT EVIDENCE |
| Content identity | Independently computed digest of retrieved bytes | Digests match under same algorithm | DISTINCT or CONFLICT per context |
| Provenance | Source, actor, and capture metadata | Provenance claim is supported | NOT TESTED / BLOCKED |
| Freshness | Capture time and source revision | Evidence refers to the claimed snapshot | INSUFFICIENT EVIDENCE |
| Review independence | Reviewer identity and decision record | Reviewer is independent of the claim author where required | REVIEW REQUIRED |

## Decision discipline
- MATCHED requires agreement on the identity dimensions relevant to the claim.
- DISTINCT means the evidence establishes separate artifacts.
- CONFLICT means evidence makes incompatible claims about the same asserted identity.
- INSUFFICIENT EVIDENCE means required proof is absent or inconclusive.
- BLOCKED means a dependency or access failure prevents a sound decision.

## Boundary
This matrix is a review aid, not an automated verdict. Human review remains necessary for ambiguous provenance and policy interpretation. It does not authorize source mutation or deletion.
