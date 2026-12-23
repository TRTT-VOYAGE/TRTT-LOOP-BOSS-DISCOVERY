# Event Idempotency, Ordering and Concurrency

**Parent PR:** #617
**Parent merge commit:** `df9e08ebadb8e7054f44fe6a9af15f599aa0c0c7`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define integrity requirements for event ingestion when the same decision event is submitted more than once or events arrive out of chronological order.

## Identity and idempotency
- event_id must be unique within the ledger's defined identity domain.
- A retry of the same event must retain the same event_id and payload identity.
- Reuse of an event_id with different material content is an integrity conflict, not an update.
- Store an operation/request correlation ID separately from event_id.
- Do not claim exactly-once processing unless the storage and transaction design proves it.

## Ordering
- recorded_at expresses when the ledger accepted the event.
- effective_at expresses when the disposition applies.
- Provider timestamps and local receipt timestamps must not be conflated.
- Late-arriving events remain in the ledger and trigger reconciliation if they affect the reconstructed state.

## Concurrency
- Concurrent corrections to the same prior event must be retained as separate events.
- Conflicting successors must be flagged for explicit resolution; last-write-wins is prohibited as an implicit policy.
- A concurrency resolution must cite the authority and evidence that support it.

## Acceptance criteria
1. Duplicate event IDs with identical payloads are recognized as retries.
2. Duplicate IDs with differing payloads are integrity exceptions.
3. Out-of-order events remain visible and trigger reconciliation.
4. Concurrent successors are not silently overwritten.
5. No exactly-once guarantee is claimed without implementation evidence.

## Verification boundary
Documentation-only specification. Transactional storage, concurrency controls and idempotency tests are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**