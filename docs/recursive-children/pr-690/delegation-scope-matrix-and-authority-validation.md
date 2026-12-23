# Delegation Scope Matrix and Authority Validation

**Parent PR:** #690  
**Parent merge commit:** `4684c7569ed43c836ef35beef11917dcbf668702`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Scope matrix fields
delegation_id, delegator_role, delegate_role, resource_scope, permitted_actions, excluded_actions, effective_period, evidence_reference, revocation_condition and verification_status.

## Validation rules
- Match the requested action to an explicit permitted action.
- Confirm repository and platform controls independently.
- Treat absent or expired delegation as BLOCKED.
- Keep merge, release, deployment, permission changes and data export distinct.
- Record revocation as a new event; preserve the prior grant record.

## Acceptance
Every action is within an explicit scope and period; unknown authority is never inferred.

## Verification boundary
Documentation-only matrix. No role, permission or delegation setting was changed.
