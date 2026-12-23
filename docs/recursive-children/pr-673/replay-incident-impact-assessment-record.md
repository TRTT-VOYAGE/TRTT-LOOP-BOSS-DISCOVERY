# Replay Incident Impact Assessment Record

Parent PR: #673
Parent merge commit: `a6ba1671682472bc187326c6c95cad297474c26f`
Child position: 1 of exactly 2

## Purpose
Separate confirmed effects from suspected or unknown impact during replay incident triage.

## Required fields
assessment_id, incident_id, affected_operation_ids, affected_resource_scope, observation_window, authoritative_source_refs, confirmed_effects, suspected_effects, excluded_scope, uncertainty, assessor and recorded_at.

## Assessment rules
- Distinguish observed facts from hypotheses.
- Use authoritative transaction or system records for effect confirmation.
- Record the search method and its coverage.
- Unknown or inaccessible records remain NOT VERIFIED.
- Do not infer absence of impact from missing telemetry.
- Append reassessments; do not overwrite earlier conclusions.

## Outcomes
NO_CONFIRMED_EFFECT, CONFIRMED_EFFECT, POSSIBLE_EFFECT, INSUFFICIENT_EVIDENCE or BLOCKED.

## Acceptance criteria
Impact statements are scoped, evidence-backed and uncertainty-labelled.

## Verification boundary
Documentation-only record design. No incident impact was assessed.