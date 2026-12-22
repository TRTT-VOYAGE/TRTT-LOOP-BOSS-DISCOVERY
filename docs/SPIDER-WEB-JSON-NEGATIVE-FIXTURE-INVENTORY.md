# JSON Negative Fixture Inventory

Parent: PR #318 — JSON Consumer Negative Case Catalog

## Purpose
Track synthetic fixtures used to exercise malformed or adversarial JSON consumer inputs.

| Fixture ID | Scenario | Fixture path | Digest | Expected classification | Test reference |
|---|---|---|---|---|---|
| | | | NOT TESTED | | |

## Fixture governance
- Use synthetic content only.
- Keep one scenario per fixture where practical.
- Record exact fixture bytes and digest.
- Never store credentials, personal data, or production evidence.
- Do not overwrite a fixture after it has been referenced; create a new ID.
- Remove temporary test data only within the test's own isolated temporary directory.

## Boundary
This inventory does not create fixtures or claim tests have run. It is not a production security certification.