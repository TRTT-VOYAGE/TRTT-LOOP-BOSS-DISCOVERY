# Authorization Validation Observability Fields

**Parent PR:** #632
**Parent merge commit:** `8da73093f163beeedd4f48e67d0fd49f0e1dee23`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify the minimum operational telemetry for understanding authorization validation outcomes without exposing secrets.

## Fields
validation_id, authorization_id, authorization_revision, actor_reference, action_code, target_reference, started_at, completed_at, duration_ms, identity_result, scope_result, validity_result, revocation_result, replay_result, platform_gate_result, final_outcome, failure_code, evidence_refs and correlation_id.

## Privacy and integrity
1. Prefer stable pseudonymous references over personal data.
2. Never record tokens, passwords, private keys or secret values.
3. Restrict access to detailed validation logs.
4. Record retention and access policy separately.
5. Protect timestamps and event ordering from silent mutation.
6. Aggregate metrics must preserve the distinction between PASS, FAIL, NOT VERIFIED and BLOCKED.

## Acceptance criteria
- Fields support tracing a single validation attempt.
- Secret material is excluded.
- Outcomes remain semantically distinct.
- Access and retention constraints are documented.
- Telemetry is not treated as proof of enforcement.

## Verification boundary
Documentation-only telemetry schema. Instrumentation, privacy controls and log integrity are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**