# Verifier Contract Field Catalog

Parent: PR #306 — Verifier Output Schema Stability Contract

## Purpose
Provide a review catalog for fields consumers may encounter in verifier output, without inventing fields not confirmed by the implementation.

## Catalog record format
| Field name | Observed in exact revision? | Type | Required? | Meaning | Consumer action |
|---|---|---|---|---|---|
| | NOT TESTED | | | | |

## Rules
- Populate rows only after inspecting the exact verifier revision and its tests.
- Cite the source file and line range in the review record.
- Distinguish required from optional fields.
- Record unknown fields without assigning speculative meaning.
- Treat a missing observation as NOT TESTED, not as evidence that a field does not exist.
- Re-run compatibility tests when field types or meanings change.

## Boundary
This template intentionally contains no assumed production field list. It does not declare a formal schema or claim implementation support. No network, crawler, GPU, LOOP, deployment, or secrets.