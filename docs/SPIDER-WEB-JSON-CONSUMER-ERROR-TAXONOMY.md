# JSON Consumer Error Taxonomy

Parent: PR #318 — JSON Consumer Negative Case Catalog

## Purpose
Separate parsing, contract, integrity, and execution errors so consumers do not collapse distinct failures into a misleading generic result.

| Category | Example | Evidence to retain | Suggested classification |
|---|---|---|---|
| Parse | Invalid JSON syntax | Raw stdout and parser error | FAIL |
| Shape | Wrong top-level type | Input fixture and validation result | FAIL |
| Contract | Missing/wrong-type required field | Contract revision and fixture | FAIL |
| Integrity | Digest or byte-count mismatch | Original and observed bytes metadata | FAIL |
| Execution | Non-zero process exit | Exact command and exit status | FAIL |
| Evidence gap | Required artifact unavailable | Missing reference and retrieval result | NOT TESTED or BLOCKED |

## Handling rules
- Preserve the original error stream.
- Do not map all errors to success-shaped JSON.
- Keep parse errors distinct from verifier-reported validation failures.
- Record unknown categories without inventing their semantics.
- Do not promote dependent claims after a prerequisite failure.

## Boundary
This taxonomy is guidance only; it does not assert current CLI error codes or output fields.