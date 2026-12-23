# Replay Validation Evidence Ledger

**Parent PR:** #638
**Parent merge commit:** `d1fe90cbbf47edbc68cc26643dd2b01382623b15`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define the evidence record needed to demonstrate replay-validation behavior for a single operation.

## Required fields
replay_review_id, validation_id, authorization_id, operation_id, canonical_request_digest, actor_reference, target_reference, action_code, first_seen_at, subsequent_seen_at, replay_classification, expected_result, observed_result, storage_revision and evidence_refs.

## Replay classifications
FIRST_SEEN, IDENTICAL_RETRY, ALTERED_REPLAY, CONSUMED_GRANT_REUSE, EXPIRED_GRANT_REPLAY, REVOKED_GRANT_REPLAY, CONCURRENT_REPLAY and STATE_UNAVAILABLE.

## Evidence rules
1. Record request digests, not secret request bodies.
2. Preserve first-seen and subsequent observations.
3. Distinguish expected from observed behavior.
4. Record concurrency and storage consistency evidence.
5. Missing telemetry is NOT VERIFIED, not PASS.

## Acceptance criteria
- Each replay attempt is independently traceable.
- Altered requests are distinguished from retries.
- No secrets are recorded.
- Expected and observed results are separate.
- Ledger updates are append-only.

## Verification boundary
Documentation-only ledger schema. Replay telemetry and storage controls are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**