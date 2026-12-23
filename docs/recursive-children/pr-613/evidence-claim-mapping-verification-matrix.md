# Evidence Claim Mapping and Verification Matrix

**Parent PR:** #613
**Parent merge commit:** `ca88e579f4fd56570287793b0cad9c334339bb9e`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how each evidence reference supports a specific statement in a decision rationale. This specification prevents one source from being treated as blanket proof for unrelated claims.

## Claim mapping fields
Each mapping SHOULD contain:
- `claim_id`: stable identifier for the exact proposition.
- `claim_text`: concise, falsifiable statement being assessed.
- `evidence_id`: reference to the source observation.
- `relationship`: directly_supports, partially_supports, contradicts, contextual_only, or does_not_address.
- `support_scope`: limits on what the source establishes.
- `freshness_as_of`: date/time at which the source was considered current.
- `reviewer_note`: concise explanation of relevance and limitation.

## Verification status model
Use only explicit labels:
- PASS — the stated claim is supported within the recorded scope.
- FAIL — the evidence contradicts the stated claim or required condition.
- NOT TESTED — no test was performed.
- NOT VERIFIED — available evidence is insufficient or source identity is uncertain.
- BLOCKED — verification cannot proceed because of an identified dependency or permission boundary.
- TODO — a defined verification step remains outstanding.

A PASS applies only to the named claim and its stated scope. It does not certify the entire decision, product, repository, or system.

## Conflict and freshness handling
1. Record contradictory evidence as a separate mapping; do not discard it.
2. Prefer neither the newest nor the oldest source automatically. Explain why one source is more authoritative or applicable.
3. Mark time-sensitive evidence stale when its validity window has elapsed or its underlying state may have changed.
4. If evidence conflicts cannot be reconciled, use NOT VERIFIED or BLOCKED and preserve both references.
5. A claim with no linked evidence cannot receive PASS.

## Acceptance criteria
1. Every mapping identifies one claim and one evidence reference.
2. Relationship and support scope are explicit.
3. Contradictions and stale evidence remain visible.
4. Status labels are not generalized beyond the claim reviewed.
5. No evidence mapping independently grants authority or permission.

## Verification boundary
Documentation-only specification. Automated claim mapping, evidence freshness evaluation, and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**