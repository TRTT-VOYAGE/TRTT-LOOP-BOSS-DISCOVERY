# Replay Evidence Retention and Correction Procedure

**Parent PR:** #669
**Parent merge commit:** `aea50057b3ac6626760a0d4caa458fddd0251f34`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify how replay evidence is retained and corrected without rewriting prior observations.

## Procedure
1. Assign each observation a stable evidence_id.
2. Store the source revision, observation timestamp and collection method.
3. Preserve the original observation unchanged.
4. For an error, append a correction event with correction_reason and supersedes_evidence_id.
5. Keep both original and corrected records discoverable.
6. Record retention exceptions and access limitations.
7. Do not retain secrets or unnecessary personal data.

## Required correction fields
correction_id, evidence_id, correction_reason, corrected_value_reference, authority_reference, recorded_at and reviewer.

## Acceptance criteria
- Original observations remain immutable.
- Corrections are traceable and justified.
- Retention exceptions are explicit.
- Access controls are not weakened by this procedure.

## Verification boundary
Documentation-only procedure. Storage immutability and retention enforcement are NOT TESTED.