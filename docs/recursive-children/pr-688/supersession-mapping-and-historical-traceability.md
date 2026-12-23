# Supersession Mapping and Historical Traceability

**Parent PR:** #688  
**Parent merge commit:** `4bcb237213537d9c70fa2b9b177c2551eca7e48b`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Supersession map
For each replaced or corrected record, preserve the original identifier, successor identifier, reason, timestamp, authority basis, affected fields and whether the successor is complete or provisional.

## Traceability rules
- Supersession does not mean deletion or invalidation of history.
- Preserve links from old to new and new to old.
- Distinguish correction, clarification, scope change and withdrawal.
- A withdrawn claim remains discoverable with its reason.
- Broken links remain visible as integrity exceptions.

## Acceptance
Historical and current views can be traversed without losing context or implying that a later record existed earlier.

## Verification boundary
Documentation-only mapping standard. No live records were superseded.
