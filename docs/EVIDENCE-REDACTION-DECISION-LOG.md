# Evidence Redaction Decision Log

Parent: PR #336 — Evidence Capture Redaction Policy

## Purpose
Record each redaction decision so reviewers can understand what was withheld and why without exposing the protected value.

## Decision record
| Field | Description |
|---|---|
| Decision ID | Stable identifier |
| Evidence artifact | Non-sensitive artifact reference |
| Data category | Credential, personal data, secret, or other |
| Location | Path/field/byte range, safely described |
| Action | Redacted, retained, or escalated |
| Rationale | Policy basis |
| Reviewer | Authorized reviewer or TODO |
| Verification | PASS / FAIL / NOT TESTED |

## Rules
- Never include the secret or personal value in this log.
- Preserve original evidence only in an authorized protected system.
- Record the digest and custody reference where permitted.
- Escalate ambiguous classifications instead of guessing.

## Boundary
This is a documentation template, not a redaction engine.