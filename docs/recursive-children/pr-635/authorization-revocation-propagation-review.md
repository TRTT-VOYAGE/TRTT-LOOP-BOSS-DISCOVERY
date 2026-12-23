# Authorization Revocation Propagation Review

**Parent PR:** #635
**Parent merge commit:** `38a6c16893248f5d056a3a7cce9482c105e8f399`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how a revocation event is checked across systems that may cache or replicate authorization state.

## Review procedure
1. Identify the authoritative revocation event and effective_at timestamp.
2. List each consumer or cache within the declared authorization scope.
3. Record the last observed revision and last successful refresh per consumer.
4. Compare consumer state with the authoritative revocation state.
5. Record propagation lag, failed refreshes and unreachable consumers.
6. Do not treat an unconfirmed consumer as revoked or synchronized.
7. Keep affected actions BLOCKED until required propagation evidence is available.

## Required fields
revocation_review_id, authorization_id, revocation_event_id, consumer_id, observed_revision, observed_at, propagation_result, lag_ms, exception_refs and reviewer.

## Acceptance criteria
- Authoritative revocation event is pinned.
- Consumer coverage is explicit.
- Unreachable consumers remain NOT VERIFIED.
- Propagation gaps do not silently permit use.
- Review results are append-only.

## Verification boundary
Documentation-only procedure. No live revocation propagation or cache invalidation was tested.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**