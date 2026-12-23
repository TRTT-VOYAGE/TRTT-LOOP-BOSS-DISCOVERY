# Append-Only Correction Linkage — Validation Checklist

Parent: PR #406 — Append-Only Correction Linkage Rules

## Validation
- [ ] Correction ID is unique.
- [ ] Every referenced predecessor ID exists or is explicitly UNKNOWN/BLOCKED.
- [ ] Relationship type is declared and used consistently.
- [ ] Corrected claims and affected fields are identified precisely.
- [ ] Reason and supporting evidence are recorded.
- [ ] Author/accountable actor and timestamp are present or explicitly unknown.
- [ ] Prior record remains unchanged and accessible.
- [ ] Conflicts and unresolved questions remain visible.
- [ ] Reviewer and outcome are appended.

## Invalid patterns
- Rewriting the prior entry in place.
- Removing failed or disputed entries.
- Claiming digest equality proves source authenticity.
- Treating a successor as proof that the predecessor never existed.
- Closing a correction without evidence.

Outcome: PASS / FAIL / NOT TESTED / BLOCKED. This is a documentation control only; it does not modify or delete records.