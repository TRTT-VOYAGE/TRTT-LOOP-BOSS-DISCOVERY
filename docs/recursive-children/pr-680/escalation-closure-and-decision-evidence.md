# Escalation Closure and Decision Evidence

**Parent PR:** #680  
**Parent merge commit:** `2f6be47e251115b97dfea59c25c8e646b621e23d`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Purpose
Define the minimum evidence required to close an escalation without erasing unresolved questions or implying that a decision was executed.

## Closure record
- escalation_id and originating incident_id;
- triggering condition and initial evidence references;
- routed role and acknowledged owner;
- decision maker and authority basis;
- decision: ACCEPTED, REJECTED, DEFERRED or OUT_OF_SCOPE;
- conditions, limitations and unresolved risks;
- implementation status: NOT_STARTED, IN_PROGRESS, VERIFIED or BLOCKED;
- verification evidence and follow-up reference.

## Closure rules
- A decision record is not proof of implementation.
- A deferred or rejected escalation remains discoverable.
- Closure requires explicit disposition of every material open question.
- Corrections append a superseding record and preserve the original.
- Platform-enforced controls remain mandatory.

## Acceptance criteria
- Decision authority is traceable.
- Decision and execution status are separate fields.
- Unresolved risks have an owner or remain UNASSIGNED.
- No production outcome is inferred from documentation alone.

## Verification boundary
Documentation-only record template. No live escalation, decision or production closure was performed.