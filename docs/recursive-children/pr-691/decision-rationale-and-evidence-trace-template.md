# Decision Rationale and Evidence Trace Template

**Parent PR:** #691  
**Parent merge commit:** `34c4a0c68367f9d1bc9deccce140ce5eb7323078`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Rationale fields
decision_id, question_decided, options_considered, selected_disposition, authority_basis, evidence_refs, assumptions, constraints, alternatives_rejected, rationale, dissent, unresolved_risks and review_reference.

## Decision quality rules
- Separate facts, assumptions and value judgments.
- Link each material claim to evidence or mark it unsupported.
- Record why alternatives were rejected.
- Keep dissent and unresolved risks visible.
- Do not infer implementation from an accepted decision.

## Acceptance
A reviewer can reconstruct what was decided, by whom, within what authority and on what evidence.

## Verification boundary
Documentation-only template. No live decision was made.
