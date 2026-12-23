# Review Record Identity Fields Contract

Parent: PR #346 — Review Record Integrity Audit Checklist

## Required fields
| Field | Requirement | Missing-value handling |
|---|---|---|
| Review ID | Stable unique identifier | Reject or mark INVALID |
| Reviewer identity | Authenticated account reference | NOT VERIFIED |
| Reviewed artifact | Exact immutable reference | BLOCKED |
| Artifact revision | Full commit/digest | BLOCKED |
| Review scope | Explicit inclusions/exclusions | TODO |
| Decision | PASS / FAIL / BLOCKED / NOT TESTED | TODO |
| Timestamp | Recorded with timezone | NOT RECORDED |
| Evidence links | Exact URLs/paths | TODO |

## Integrity rules
Do not infer reviewer identity from display text. Do not treat a timestamp as proof of authenticity. Preserve amendments as new records with links to the prior record.

## Boundary
Contract proposal only; it does not authenticate any review.