# Review Record Integrity Audit Checklist

Parent: PR #322 — Evidence Review Record Amendment Protocol

## Audit checks
- [ ] Original record identifier is stable.
- [ ] Original digest recomputes from retained bytes.
- [ ] Amendment links to the correct original.
- [ ] Amendment does not overwrite prior content.
- [ ] Corrected value has supporting evidence.
- [ ] Outcome impact is explicit.
- [ ] Dependent claims were reconsidered where required.
- [ ] Reviewer and UTC time are recorded.

## Result
PASS / FAIL / NOT TESTED / BLOCKED — identify exact artifacts and scope.

## Limitation
A digest check detects byte differences relative to supplied metadata; it does not prove producer identity or immutable custody.