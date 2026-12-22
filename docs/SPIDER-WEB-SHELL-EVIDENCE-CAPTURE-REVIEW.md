# Shell Evidence Capture Review Checklist

Parent: PR #307 — Cross-Shell Verification Capture Notes

## Review objective
Assess whether a captured verifier run preserves enough context for an independent reviewer.

## Required capture package
- Exact verifier command and working directory.
- Shell name and version.
- Verifier revision and input artifact identifiers.
- stdout and stderr as separate original files.
- Exit status recorded independently.
- UTC capture time and operator identity where available.
- Digests and byte counts where computed.

## Review checklist
- [ ] Streams are separate and unedited.
- [ ] Exit status was captured immediately.
- [ ] No pipeline status ambiguity remains.
- [ ] Input paths resolve to the recorded artifacts.
- [ ] Shell/runtime details are present.
- [ ] Any redaction is documented and does not alter evidence interpretation.

## Result labels
PASS only when all required capture properties are evidenced. Otherwise use FAIL, NOT TESTED, or BLOCKED with a concise reason.

## Boundary
This checklist does not authenticate the operator or guarantee artifact custody. It does not authorize secrets handling, network access, GPU, LOOP, or deployment.