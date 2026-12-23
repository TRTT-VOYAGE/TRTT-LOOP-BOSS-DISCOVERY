# Replay Integrity Remediation Evidence Template

Parent PR: #671
Parent merge commit: `6fe92f84df4fbb96a6077a2aab3f0fa61c3b6599`
Child position: 2 of exactly 2

## Required record
remediation_id, incident_or_review_id, failure_class, affected_evidence_ids, detection_reference, original_revision, corrective_action, authority_reference, reviewer, recorded_at, verification_method and outcome.

## Procedure
1. Preserve the original finding and source references.
2. Identify the smallest affected scope.
3. Record the approved corrective action and its authority.
4. Execute only within the authorized environment and permission boundary.
5. Capture before/after evidence without exposing secrets.
6. Re-run the relevant validation against a pinned revision.
7. Append the outcome and unresolved limitations.

## Outcomes
REMEDIATED, PARTIALLY_REMEDIATED, NOT_VERIFIED, BLOCKED or REJECTED. A remediation record does not itself certify the underlying system.

## Acceptance criteria
All changes are traceable, authority is explicit, and the original evidence remains discoverable.

## Verification boundary
Documentation template only; no remediation action was performed.