# Escalation Routing and Authority Matrix

**Parent PR:** #680  
**Parent merge commit:** `2f6be47e251115b97dfea59c25c8e646b621e23d`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Purpose
Make escalation routing explicit while preserving the Owner's decision authority and repository/platform controls.

## Routing matrix
| Condition | Route | Required record |
|---|---|---|
| Evidence incomplete or conflicting | Evidence steward / designated reviewer | Gap and conflict references |
| Suspected authorization misuse | Security owner / authorized incident lead | Authorization and audit references |
| External effect uncertain | Workflow owner and affected service owner | Reconciliation status |
| Scope or risk exceeds delegated authority | Human Owner | Decision request and scope |
| Required platform control blocks action | Repository/platform administrator through approved process | Control name and block evidence |

## Authority boundaries
- Routing does not grant new permissions.
- No actor may bypass required reviews, checks, rulesets or access controls.
- The Human Owner retains decisions outside explicitly delegated scope.
- Unknown ownership is recorded as UNASSIGNED and remains BLOCKED.

## Acceptance criteria
- Every escalation has a named role, trigger and evidence bundle.
- Unassigned routes remain visible.
- Escalation does not silently authorize remediation or resumption.

## Verification boundary
Documentation-only authority matrix. No live notification or escalation channel was exercised.