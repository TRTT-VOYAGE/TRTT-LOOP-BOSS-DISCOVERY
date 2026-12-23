# Evidence Freshness Policy Classification Matrix

**Parent PR:** #626
**Parent merge commit:** `d6fc7b774ecb5c8eb50a1927269120e452df3443`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Help reviewers decide whether evidence is sufficiently current for the specific claim being assessed.

## Freshness classes
| Class | Typical use | Review expectation |
|---|---|---|
| STATIC_REFERENCE | Historical standards or immutable publications | Recheck when revision history changes |
| SLOW_CHANGING | Stable organizational or technical facts | Recheck on material event or scheduled review |
| PERIODIC | Metrics, inventories or scheduled datasets | Recheck against the next source release |
| VOLATILE | Availability, prices, service status or current policies | Recheck close to the decision time |
| EVENT_BOUND | Incident, release or one-time transaction | Verify against the event's authoritative record |

## Policy rules
1. The claim owner defines freshness needs based on decision impact and source behavior.
2. Do not invent universal expiry intervals.
3. Record the policy version and freshness_as_of timestamp.
4. A source may be historically valid but stale for a current-state claim.
5. A freshness failure changes verification status; it does not rewrite the historical observation.

## Acceptance criteria
- Claim classes are linked to an explicit freshness rationale.
- No unsupported universal TTL is asserted.
- Volatile facts require near-decision rechecking.
- Historical validity is distinguished from current sufficiency.
- Policy changes are versioned and append-only.

## Verification boundary
Documentation-only matrix. Automated freshness calculation and alerting are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**