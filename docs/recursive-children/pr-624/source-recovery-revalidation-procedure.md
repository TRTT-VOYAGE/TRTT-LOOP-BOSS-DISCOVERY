# Source Recovery and Revalidation Procedure

**Parent PR:** #624
**Parent merge commit:** `5de12cb9dce8d650ead5ca5c79311695bb0a4f36`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify how an unavailable or integrity-uncertain evidence source may be rechecked without replacing historical observations.

## Procedure
1. Reference the original evidence_id and open exception/incident record.
2. Resolve the source using its canonical identity; do not rely solely on a redirected URL.
3. Capture the newly observed revision, timestamp, provider and access context.
4. Compare the new source with the recorded revision using a documented method.
5. Record whether content is identical, changed, unavailable or not comparable.
6. If content changed, create a new evidence record and map it to affected claims separately.
7. Reassess claim support and freshness; retain earlier verification outcomes.
8. Close the exception only with explicit resolution evidence and reviewer rationale.

## Prohibited shortcuts
Do not overwrite a historical source revision, silently substitute a mirror, infer equivalence from matching titles, or treat successful retrieval as proof of unchanged content.

## Acceptance criteria
- Original and recovered observations remain separately addressable.
- Comparison method and limitations are recorded.
- Changed sources create new evidence records.
- Claim reassessment is explicit.
- Recovery does not retroactively erase uncertainty.

## Verification boundary
Documentation-only procedure. Automated source comparison and integrity validation are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**