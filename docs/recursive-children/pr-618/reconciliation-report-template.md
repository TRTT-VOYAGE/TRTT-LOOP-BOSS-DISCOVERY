# Reconciliation Report Template

**Parent PR:** #618
**Parent merge commit:** `560b7eee671b8432c14427f53f448db6bac49c23`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Provide a repeatable structure for recording the result of a decision-ledger reconciliation.

## Required report sections
1. **Identity:** reconciliation_id, decision_id, report_version and reviewed_at.
2. **Scope:** event range, repositories/sources inspected and exclusions.
3. **Event inventory:** event_ids, recorded_at, effective_at and event types.
4. **Authority review:** authority references and verification status.
5. **Evidence review:** evidence_refs, source revisions, missing references and freshness.
6. **Reconstructed disposition:** current disposition, effective time and scope limits.
7. **Exceptions:** duplicates, orphaned events, broken links, contradictions and ordering anomalies.
8. **Conclusion:** PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED or TODO, with rationale.
9. **Reviewer and limitations:** reviewer identity/reference, method and known gaps.

## Reporting rules
- A report describes only the decision_id and event range reviewed.
- A partial review must be labelled partial.
- Missing evidence is listed, not silently omitted.
- Re-running reconciliation creates a new report version linked to the prior report.
- A report cannot create or extend Owner authorization.

## Acceptance criteria
1. All required report sections are present.
2. Conclusion is scoped and evidence-linked.
3. Exceptions and missing records remain visible.
4. Reports are append-only and version-linked.
5. The template does not claim automated validation.

## Verification boundary
Documentation-only template. Report generation, automated completeness checks and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**