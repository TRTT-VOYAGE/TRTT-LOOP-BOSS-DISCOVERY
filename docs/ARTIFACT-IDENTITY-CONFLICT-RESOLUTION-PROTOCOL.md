# Artifact Identity Conflict Resolution Protocol

Parent: PR #351 — Artifact Identity Reconciliation Checklist

## Purpose
Resolve conflicting artifact identifiers without overwriting prior evidence or guessing which record is authoritative.

## Protocol
1. Preserve every conflicting record and its original reference.
2. Compare immutable identifiers: repository, path, commit SHA, digest, and timestamp.
3. Separate identity mismatch from content mismatch.
4. Record the evidence supporting each candidate mapping.
5. Escalate unresolved conflicts to an independent reviewer.
6. Add a new reconciliation decision linked to all prior records.

## Decision states
MATCHED, DISTINCT, CONFLICT, INSUFFICIENT EVIDENCE, or BLOCKED.

## Boundary
Protocol only; no record is renamed, overwritten, or deleted.