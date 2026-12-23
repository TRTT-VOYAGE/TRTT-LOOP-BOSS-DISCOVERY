# JSON Duplicate-Key Parser Behavior Matrix

Parent: PR #338 — JSON Negative Fixture Inventory

## Purpose
Make duplicate-key behavior explicit because parsers may reject duplicates or silently keep one value.

## Review matrix
| Input shape | Strict policy | Observed parser behavior | Status |
|---|---|---|---|
| Same scalar key twice | Reject | NOT TESTED | NOT TESTED |
| Same key with object/scalar | Reject | NOT TESTED | NOT TESTED |
| Same key with null/value | Reject | NOT TESTED | NOT TESTED |
| Duplicate nested key | Reject | NOT TESTED | NOT TESTED |

## Acceptance
- Select and document one policy.
- Test all supported parser implementations.
- Never rely on last-key-wins behavior without an explicit compatibility decision.
- Preserve the original input bytes for evidence.

## Boundary
Documentation only; parser behavior remains unverified until tests run.