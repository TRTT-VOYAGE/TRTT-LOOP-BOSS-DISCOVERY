# Source Integrity Incident Record

**Parent PR:** #624
**Parent merge commit:** `5de12cb9dce8d650ead5ca5c79311695bb0a4f36`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define the minimum incident record when evidence source integrity is questioned.

## Required fields
incident_id, evidence_id, source_type, source_uri, recorded_revision, observed_revision, observed_at, exception_category, detection_method, affected_claim_ids, impact_scope, reviewer, evidence_refs and current_status.

## Incident handling
1. Preserve the original evidence record and the first detection observation.
2. Record the exact mismatch or access failure; avoid speculative cause attribution.
3. Identify affected claims and downgrade their verification status where needed.
4. Keep incident updates as new events referencing the same incident_id.
5. Close only when resolution evidence is recorded; closure does not erase the incident.
6. If a security or privacy exposure is suspected, stop disclosure and follow the relevant authorized incident process.

## Acceptance criteria
- Incident identity and evidence links are stable.
- Observations and updates are append-only.
- Impacted claims are explicitly identified.
- Root cause is not guessed.
- Closure is evidence-backed and preserves history.

## Verification boundary
Documentation-only incident record. Incident response tooling, alerting and runtime controls are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**