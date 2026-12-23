# Confidence Calibration and Dispute Handling

**Parent PR:** #681  
**Parent merge commit:** `b1d596569df3a0be8ef1e59e929541cd59d7fd45`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Confidence labels
- CONFIRMED: directly supported by sufficient, integrity-checked evidence within scope.
- PARTIALLY_SUPPORTED: some elements are evidenced; material gaps remain.
- UNVERIFIED: evidence is absent, inaccessible or not validated.
- DISPUTED: credible sources conflict or a substantiated challenge remains open.

## Calibration safeguards
- Confidence is not a probability, severity score or operational authorization.
- Record the rationale, evidence references, reviewer and assessment time.
- Do not upgrade confidence solely because multiple records repeat the same upstream source.
- Missing evidence is not evidence that an event did not occur.
- Preserve minority findings and unresolved contradictions.

## Dispute workflow
1. Register the challenge and the exact claim contested.
2. Preserve both supporting and conflicting evidence references.
3. Identify an independent reviewer where practical.
4. Record the disposition and rationale without overwriting prior labels.
5. Append a superseding assessment when new evidence changes the conclusion.

## Acceptance criteria
- Every label has a documented rationale.
- Conflicts and uncertainty remain discoverable.
- No confidence label alone authorizes remediation or replay.

## Verification boundary
Documentation-only classification guidance. No live evidence or incident was assessed.
