# Replay Incident Escalation and Owner Decision Log

Parent PR: #673
Parent merge commit: `a6ba1671682472bc187326c6c95cad297474c26f`
Child position: 2 of exactly 2

## Required fields
decision_event_id, incident_id, escalation_reference, decision_authority, decision_scope, decision, rationale, evidence_refs, constraints, effective_at, recorded_at and supersedes_event_id.

## Decision values
CONTINUE_BLOCKED, AUTHORIZE_CONTAINMENT, REQUEST_MORE_EVIDENCE, AUTHORIZE_RECOVERY_REVIEW and CLOSE_WITH_LIMITATIONS.

## Controls
A decision applies only to its explicit scope. It cannot waive GitHub branch protections, required reviews, security controls or third-party platform restrictions. Missing authority evidence results in BLOCKED.

## Audit rules
Preserve the request, decision and any later correction as separate events. Do not infer approval from silence.

## Acceptance criteria
Decision authority and scope are explicit; evidence and constraints are linked; history is append-only.

## Verification boundary
Documentation-only decision log. No incident decision or containment action was made.