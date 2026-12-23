# Reassessment Versioning and Change Log

**Parent PR:** #682  
**Parent merge commit:** `702de85dad852a975fa5ab1947228f7892e9aa6b`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Version record
Each reassessment entry should include:
- assessment_id and monotonically increasing revision;
- prior_revision and supersedes_reference;
- change_timestamp and author/reviewer role;
- change_trigger and evidence references added or challenged;
- fields changed, with prior and new values where safe;
- rationale and impact on prior conclusions;
- unresolved questions and follow-up ownership.

## Change-control rules
- Never edit history to make a later conclusion appear original.
- Corrections create a new revision and preserve the superseded record.
- A revision may narrow or broaden scope only with explicit rationale.
- Reopening an assessment does not erase a prior closure decision.
- Keep private or sensitive source data outside public changelogs; reference approved evidence identifiers only.

## Acceptance criteria
- Revision lineage is traversable in both directions.
- Each material change is attributable and explained.
- Superseded records remain discoverable.
- Version status does not imply implementation or production state.

## Verification boundary
Documentation-only versioning specification. No repository history or external incident record was modified by this document.
