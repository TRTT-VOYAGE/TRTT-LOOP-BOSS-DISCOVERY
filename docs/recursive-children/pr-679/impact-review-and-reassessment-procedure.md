# Impact Review and Reassessment Procedure

**Parent PR:** #679  
**Parent merge commit:** `5f4dd82c52be2ff42e9238cacf5c85812d28fea4`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Purpose
Define a repeatable review process for replay-incident impact assessments when evidence changes or uncertainty remains.

## Review sequence
1. Pin the assessment revision and its evidence references.
2. Check evidence provenance, integrity and scope.
3. Separate direct observations from causal hypotheses.
4. Identify affected operations, consumers and external effects.
5. Record gaps, contradictions and unavailable sources.
6. Assign a reviewer with authority appropriate to the decision.
7. Append the review outcome and any superseding assessment reference.

## Reassessment triggers
- new or corrected evidence;
- integrity failure or provenance challenge;
- newly identified affected consumer or external effect;
- changed authorization or replay-state findings;
- material disagreement between evidence sources.

## Outcomes
CONFIRMED, PARTIALLY_CONFIRMED, UNRESOLVED or SUPERSEDED. An outcome must include rationale and evidence references.

## Acceptance criteria
- Reassessment never overwrites prior conclusions.
- Unresolved evidence gaps remain visible.
- A reviewer cannot expand the assessment scope without recording the reason.
- Resumption or remediation decisions remain separate from impact classification.

## Verification boundary
Documentation-only procedure. No live incident reassessment or production decision was performed.