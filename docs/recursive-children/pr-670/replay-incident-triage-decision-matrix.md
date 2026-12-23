# Replay Incident Triage Decision Matrix

**Parent PR:** #670
**Parent merge commit:** `34f240a884e548683358821386166ed9296b1efc`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Provide a consistent evidence-led classification for suspected replay-control incidents.

## Decision matrix
| Observation | Classification | Immediate handling |
|---|---|---|
| Same operation ID and identical canonical request; prior result exists | IDENTICAL_RETRY | Return/verify prior result; do not duplicate effect |
| Same operation ID with changed request digest | ALTERED_REPLAY | Block and preserve evidence |
| Consumed single-use grant used again | CONSUMED_GRANT_REUSE | Block and escalate |
| Expired or revoked authorization replayed | INVALID_AUTHORIZATION_REPLAY | Block and preserve evidence |
| Replay-state service unavailable | CONTROL_STATE_UNAVAILABLE | Fail closed for protected operation |
| Concurrent consumption has ambiguous result | CONCURRENCY_UNRESOLVED | Block further attempts pending authoritative reconciliation |

## Required record
incident_id, observed_at, operation_id, authorization_id, classification, evidence_refs, impact_status, handling_action and escalation_reference.

## Acceptance criteria
- Classification is tied to observable evidence.
- Unknown impact remains NOT VERIFIED.
- No incident severity is inferred from speculation.
- Containment respects delegated authority and platform controls.

## Verification boundary
Documentation-only triage matrix. No incident or production control was exercised.