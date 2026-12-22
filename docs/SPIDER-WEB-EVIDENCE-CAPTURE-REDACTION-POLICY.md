# Evidence Capture Redaction Policy

Parent: PR #317 — Shell Evidence Capture Review Checklist

## Purpose
Prevent accidental exposure of credentials or personal data while preserving the interpretability of evidence.

## Rules
1. Never place secrets in PR descriptions, comments, logs, or committed fixtures.
2. Prefer synthetic test data that contains no real credentials.
3. If sensitive data is encountered, stop sharing the raw capture and notify the Owner through an approved private channel.
4. Keep an unredacted source only in an authorized protected location; do not copy it into this repository.
5. Record that redaction occurred, the reason, the fields affected, and the method at a high level.
6. Ensure redaction does not alter exit codes, hashes, or the conclusion being asserted; if it does, label the derivative artifact clearly.
7. Do not claim a redacted artifact is byte-identical to the source.

## Review checklist
- [ ] Synthetic data used where possible.
- [ ] No secrets included.
- [ ] Redaction is documented.
- [ ] Derivative artifact clearly identified.
- [ ] Evidence limitations stated.

## Boundary
This policy does not provide secret storage or incident response tooling.