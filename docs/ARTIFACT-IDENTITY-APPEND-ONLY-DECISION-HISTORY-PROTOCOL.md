# Artifact Identity Append-Only Decision History Protocol

Parent: PR #397 — Artifact Identity Conflict Decision Record Template

## Record model
Each decision is a new immutable history entry with:
- Unique record ID
- Parent/candidate references
- UTC recorded-at timestamp
- Author and reviewer identities
- Evidence references and retrieval outcomes
- Decision state and rationale
- Optional correction or successor references

## Corrections
A correction creates a new entry that references the prior record and explains the changed evidence or interpretation. The earlier entry remains visible and unchanged. Do not silently rewrite a decision, reuse its ID, or remove a failed attempt.

## State transitions
DRAFT may progress to MATCHED, DISTINCT, CONFLICT, INSUFFICIENT EVIDENCE, or BLOCKED. A later correction does not erase the earlier state; it adds a linked successor decision.

## Integrity checks
- Record IDs are unique within the ledger.
- Parent and candidate references resolve or are explicitly marked unavailable.
- Timestamps use UTC ISO 8601.
- Evidence hashes identify bytes but do not prove source authenticity.
- Every state change has a reason and evidence reference.

## Boundary
Append-only history is a governance rule for records. It is not a claim that storage is technically immutable unless independent access controls and audit evidence establish that property.
