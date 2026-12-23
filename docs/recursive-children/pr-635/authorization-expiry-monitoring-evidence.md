# Authorization Expiry Monitoring Evidence

**Parent PR:** #635
**Parent merge commit:** `38a6c16893248f5d056a3a7cce9482c105e8f399`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify the evidence needed to demonstrate that an authorization expiry monitor detects validity boundaries without assuming that a scheduler or alert exists.

## Monitoring record
monitoring_id, authorization_id, authorization_revision, expires_at, evaluated_at, time_source, clock_uncertainty, evaluation_result, alert_reference, delivery_result and evidence_refs.

## Monitoring rules
1. Compare the current trusted time with the exclusive expiry boundary.
2. Preserve the time source, precision and uncertainty.
3. Record both successful and failed evaluations.
4. An alert delivery failure does not extend authorization validity.
5. If the time source is unavailable or unreliable, report NOT VERIFIED and fail closed for expiry-sensitive actions.
6. Repeated alerts reference the same authorization but remain separate observations.

## Acceptance criteria
- Expiry evaluation is auditable.
- Time provenance is recorded.
- Alert failure cannot renew authority.
- Uncertain time is not treated as PASS.
- Monitoring observations are append-only.

## Verification boundary
Documentation-only monitoring contract. No scheduler, alert integration or expiry monitor was run.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**