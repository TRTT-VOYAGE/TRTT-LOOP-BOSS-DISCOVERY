# Blocked Action Escalation Evidence Record

**Parent PR:** #620
**Parent merge commit:** `46c1c6f72450e6fd323c7eb361e7646ce379ea8d`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify how an operator records a blocked action and what evidence is needed for safe reassessment.

## Required fields
- `block_id`: stable identifier.
- `requested_action`: exact operation and intended outcome.
- `target`: repository, service or resource.
- `block_category`: AUTHORITY_MISSING, CHECK_FAILED, REVIEW_REQUIRED, PERMISSION_DENIED, DEPENDENCY_MISSING, SIDE_EFFECT_UNKNOWN, or POLICY_CONFLICT.
- `observed_at`: timestamp with timezone.
- `evidence_refs`: exact checks, API responses, repository rules or source records.
- `scope_affected`: precise portion that cannot proceed.
- `safe_alternative`: non-destructive alternative, if one exists.
- `resolution_requirement`: exact evidence or authority needed to reassess.
- `status`: OPEN, RESOLVED, SUPERSEDED, or NOT VERIFIED.

## Handling rules
1. Do not retry repeatedly when the same hard block persists.
2. Do not change scope silently to make a blocked action appear eligible.
3. Preserve the original block record after resolution.
4. A resolved block references the new evidence or authorization that changed the assessment.
5. A block record is not a request for automatic permission.

## Acceptance criteria
1. Block category and evidence are explicit.
2. Resolution requirements are actionable and bounded.
3. No blocked action is executed through a workaround that bypasses controls.
4. Resolution history is append-only.
5. Missing evidence remains NOT VERIFIED.

## Verification boundary
Documentation-only record specification. Automated escalation routing and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**