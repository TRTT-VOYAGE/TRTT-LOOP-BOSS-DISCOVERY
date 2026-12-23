# Escalation Decision Record Schema

**Parent PR:** #684  
**Parent merge commit:** `6b1f31218478af9f97ba81a481120023d434bffb`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Required fields
- decision_id and escalation_id;
- decision_timestamp and decision-maker role;
- authority_basis and scope considered;
- evidence references and verification labels;
- disposition: ACCEPTED, REJECTED, DEFERRED or OUT_OF_SCOPE;
- conditions, limitations and dissenting views;
- unresolved risks and accountable follow-up role;
- implementation_state and verification_reference;
- supersedes_reference for corrections.

## Decision integrity
- A decision records intent and authority; it does not prove execution.
- Distinguish decision-maker from implementer and verifier.
- Record rejected and deferred decisions as well as accepted ones.
- Preserve the original record when correcting or superseding it.
- Do not include secrets or unnecessary personal data in public records.

## Acceptance criteria
- Every disposition has a rationale and evidence references.
- Authority and scope are explicit.
- Implementation and verification remain separate fields.

## Verification boundary
Documentation-only schema. No live escalation decision was made or executed.
