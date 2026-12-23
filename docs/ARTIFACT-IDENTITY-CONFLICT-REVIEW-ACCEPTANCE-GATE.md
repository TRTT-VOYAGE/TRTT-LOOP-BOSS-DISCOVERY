# Artifact Identity Conflict — Review Acceptance Gate

Parent: PR #402 — Conflict Review Acceptance Matrix

## Purpose
Define the minimum evidence conditions for accepting a conflict-review outcome. The gate prevents a confident label from being assigned when required evidence is absent.

## Acceptance conditions
- [ ] Candidate identities and source references are preserved exactly.
- [ ] Every required comparison dimension is evaluated or explicitly marked NOT TESTED/BLOCKED.
- [ ] Evidence references resolve to the observations cited.
- [ ] Retrieval failures are represented as failures, not as evidence of absence.
- [ ] Digest comparisons name the algorithm and the exact bytes hashed.
- [ ] Provenance and freshness are evaluated separately from byte equality.
- [ ] Conflicting observations remain visible and are not silently normalized.
- [ ] Decision state matches the documented evidence and limitations.
- [ ] Reviewer, timestamp, rationale, and follow-up are recorded.
- [ ] Corrections link to prior records without overwriting them.

## Gate outcomes
- ACCEPT — all applicable acceptance conditions pass.
- REJECT — evidence contradicts the proposed conclusion or a required condition fails.
- DEFER — evidence is incomplete, inaccessible, or not yet tested.
- ESCALATE — unresolved conflict requires an authorized decision-maker.

## Non-claims
Acceptance of a review record is not proof of source authenticity, legal ownership, operational safety, or current availability. The gate evaluates record quality within the stated scope only.

## Append-only handling
Record every gate result with a unique ID and links to the reviewed record. A changed result must be a new linked event, not an edit that erases the prior outcome.

Documentation-only. No source mutation, deletion, or runtime activation is authorized.