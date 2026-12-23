# Artifact Identity Edge-Case Execution Checklist

Parent: PR #407 — Conflict Edge-Case Execution Protocol

## Before evaluation
- [ ] Case ID is unique and scope is explicit.
- [ ] Candidate references are preserved exactly.
- [ ] Expected outcome and evidence threshold are stated.
- [ ] Read-only access is authorized.
- [ ] No destructive or live-runtime operation is required.

## During evaluation
- [ ] Each identity dimension is compared independently.
- [ ] Retrieval tool/version and timestamp are recorded.
- [ ] Missing evidence is UNKNOWN, not a match.
- [ ] Failed retrieval is FAILED, not proof of absence.
- [ ] Digest algorithm and exact input bytes are recorded.
- [ ] Provenance and freshness remain separate claims.
- [ ] Deviations and contradictory observations are preserved.

## After evaluation
- [ ] Result uses PASS / FAIL / NOT TESTED / TODO / BLOCKED.
- [ ] Every conclusion links to evidence or states why evidence is unavailable.
- [ ] Reviewer and timestamp are recorded.
- [ ] Follow-up is assigned or explicitly unassigned.
- [ ] Corrections are appended as linked records.

## Boundary
This checklist supports documentation review only. It does not execute external tests, mutate artifacts, delete records, or authorize GPU/LOOP activation.