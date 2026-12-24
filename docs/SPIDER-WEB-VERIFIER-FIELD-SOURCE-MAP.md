# Verifier Field Source Map

Parent: PR #314 — Verifier Contract Field Catalog

## Purpose
Tie every documented verifier output field to the exact implementation and test that establishes its meaning.

| Field | Source path and lines | Test path and case | Revision | Observed type | Status |
|---|---|---|---|---|---|
| | | | | | NOT TESTED |

## Mapping rules
- Inspect the implementation at a pinned commit.
- Identify the serialization site, not merely a nearby variable.
- Identify at least one test that asserts the field's value or type.
- Record whether the field is required, optional, or conditionally emitted.
- Recheck the map whenever the implementation revision changes.
- Do not infer a field's meaning from its name alone.

## Boundary
This template contains no pre-populated field claims. It does not assert an existing schema or replace source review.