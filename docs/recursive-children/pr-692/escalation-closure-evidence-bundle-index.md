# Escalation Closure Evidence Bundle Index

**Parent PR:** #692  
**Parent merge commit:** `3cd2a8cfefe163c47035bbcd5df3bbd5bb156ff6`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Bundle index fields
bundle_id, escalation_id, decision_id, evidence_id list, source references, integrity status, scope, verifier role, verification timestamp, known gaps and superseding bundle.

## Bundle controls
- Include only approved references; do not copy secrets into the bundle.
- Mark unavailable evidence NOT VERIFIED.
- Preserve conflicting records and explain their relevance.
- Distinguish evidence supporting the decision from evidence proving execution.
- Rebuilds create a new bundle revision; prior bundles remain discoverable.

## Acceptance
Every closure claim maps to a bundle entry or explicit gap; the bundle does not overstate completeness.

## Verification boundary
Documentation-only index. No live closure bundle was assembled.
