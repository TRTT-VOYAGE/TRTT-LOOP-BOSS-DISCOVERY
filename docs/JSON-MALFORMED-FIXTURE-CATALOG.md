# Malformed JSON Fixture Catalog

Parent: PR #338 — JSON Negative Fixture Inventory

## Purpose
Catalog synthetic malformed JSON inputs for deterministic parser-contract tests.

## Fixture matrix
| Fixture ID | Condition | Expected handling | Status |
|---|---|---|---|
| JNEG-001 | Truncated object | Reject with parse error | TODO |
| JNEG-002 | Trailing comma | Reject under strict JSON | TODO |
| JNEG-003 | Invalid escape | Reject with location | TODO |
| JNEG-004 | Wrong top-level type | Schema validation failure | TODO |
| JNEG-005 | Invalid UTF-8 bytes | Decode failure before parse | TODO |
| JNEG-006 | Excessive nesting | Bounded rejection | TODO |

## Fixture rules
Use synthetic, non-sensitive payloads. Keep each fixture immutable after adoption; add a new identifier for changes. Record parser version and expected error class.

## Boundary
Inventory only; no parser is executed here.