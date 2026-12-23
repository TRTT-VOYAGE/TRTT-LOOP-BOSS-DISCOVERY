# Impact Evidence Chain and Confidence Register

**Parent PR:** #679  
**Parent merge commit:** `5f4dd82c52be2ff42e9238cacf5c85812d28fea4`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Purpose
Record how each claimed replay-incident impact is connected to observable evidence without converting assumptions into facts.

## Evidence chain
Each impact statement must identify:
- incident and operation identifiers;
- affected workflow and bounded time window;
- source evidence reference and immutable digest, where available;
- observed fact versus inferred interpretation;
- confidence label: CONFIRMED, PARTIALLY_SUPPORTED, UNVERIFIED or DISPUTED;
- reviewer, review time and superseding record reference.

## Decision safeguards
- Missing telemetry is NOT VERIFIED, not proof of no impact.
- Conflicting sources remain visible and are not silently reconciled.
- Confidence labels describe evidence quality, not incident severity.
- Corrections append a superseding entry and preserve the original.

## Acceptance criteria
- Every impact assertion has at least one evidence reference or an explicit evidence gap.
- Facts and interpretations are separated.
- Unknowns remain explicit.
- No production impact is asserted by this template alone.

## Verification boundary
Documentation-only record schema. No live telemetry, incident or production system was accessed.