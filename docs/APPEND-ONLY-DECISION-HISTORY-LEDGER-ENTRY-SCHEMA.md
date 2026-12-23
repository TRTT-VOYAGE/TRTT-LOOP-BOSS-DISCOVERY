# Append-Only Decision History — Ledger Entry Schema

Parent: PR #400 — Append-Only Decision History Protocol

## Purpose
Define the minimum fields for a durable decision-history entry. This is a conceptual documentation schema; it does not prescribe a live database or runtime service.

## Required fields
- `entry_id`: globally unique or uniquely scoped immutable entry identifier.
- `recorded_at`: timestamp with timezone; UTC preferred.
- `record_type`: decision, correction, review, exception, or linkage.
- `subject_id`: stable identity of the artifact or decision under discussion.
- `prior_entry_ids`: zero or more earlier entries that this entry extends or corrects.
- `actor`: accountable person or system identity; unknown must remain explicit.
- `claim`: concise statement being recorded.
- `evidence_refs`: references supporting the claim.
- `status`: PASS, FAIL, NOT TESTED, TODO, or BLOCKED where applicable.
- `limitations`: known scope and uncertainty.
- `integrity_digest`: optional digest with named algorithm; never treat it as producer authentication.

## Invariants
1. Existing entries are not silently edited or removed.
2. Corrections create a new entry and reference the superseded or corrected entry.
3. A missing predecessor is not fabricated; record UNKNOWN or BLOCKED.
4. Timestamps preserve their original timezone and precision.
5. Evidence references identify the exact source and retrieval context.
6. Conflicting claims remain visible and are linked for adjudication.
7. A digest is only a byte-integrity aid for the content actually hashed.

## Example record (synthetic)
- entry_id: DECISION-EXAMPLE-0002
- recorded_at: 2026-12-23T00:00:00Z
- record_type: correction
- subject_id: ARTIFACT-EXAMPLE-0007
- prior_entry_ids: [DECISION-EXAMPLE-0001]
- actor: NOT TESTED
- claim: Prior classification requires additional provenance evidence.
- evidence_refs: [SYNTHETIC-EVIDENCE-REF-02]
- status: BLOCKED
- limitations: Synthetic example; no real source was retrieved.

## Boundary
This schema is a documentation contract, not a claim that a ledger service exists. No source mutation, deletion, or runtime activation is authorized.