# Decision-to-Implementation Separation Gate

**Parent PR:** #691  
**Parent merge commit:** `34c4a0c68367f9d1bc9deccce140ce5eb7323078`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Separate state dimensions
Decision state: NOT_RECORDED, ACCEPTED, REJECTED, DEFERRED or OUT_OF_SCOPE.  
Implementation state: NOT_STARTED, IN_PROGRESS, BLOCKED or COMPLETE.  
Verification state: NOT_TESTED, FAIL, PASS or NOT_VERIFIED.

## Gate rules
- A decision cannot set implementation to COMPLETE.
- Implementation COMPLETE requires an implementation record.
- Verification PASS requires linked test or inspection evidence.
- A blocked platform control remains BLOCKED regardless of decision status.
- Corrections append a superseding state record.

## Acceptance
The three state dimensions are independently represented and cannot be collapsed into a single success flag.

## Verification boundary
Documentation-only control model. No implementation was performed or verified.
