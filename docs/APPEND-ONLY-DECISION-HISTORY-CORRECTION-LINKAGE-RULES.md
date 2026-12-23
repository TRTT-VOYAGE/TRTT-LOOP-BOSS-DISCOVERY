# Append-Only Decision History — Correction Linkage Rules

Parent: PR #400 — Append-Only Decision History Protocol

## Purpose
Make corrections traceable without erasing the original record or obscuring why a decision changed.

## Correction record requirements
Every correction must include:
- a new unique correction ID;
- the exact prior entry ID(s);
- the author or accountable actor, or UNKNOWN;
- a timestamp with timezone;
- the reason for correction;
- the precise fields or claims affected;
- evidence references supporting the correction;
- the impact on the prior decision;
- review status and any unresolved questions.

## Linkage types
- CORRECTS — changes the interpretation or value of a prior claim while preserving it.
- CLARIFIES — adds context without changing the prior claim.
- DISPUTES — records a conflicting claim that is not yet resolved.
- SUPERSEDES — identifies a newer decision for prospective use while retaining the historical decision.
- DUPLICATES — records a suspected duplicate relationship; it does not delete or merge identities.

## Required safeguards
1. Never rewrite a historical entry to make it appear that the correction was always present.
2. Never remove a failed, stale, disputed, or blocked record from the history.
3. Do not mark a correction PASS until its evidence has been reviewed.
4. Preserve both sides of unresolved conflicts.
5. Link every successor to its predecessor and state the relationship explicitly.
6. If a correction is itself wrong, append another correction; do not erase the correction chain.

## Synthetic example
- ENTRY-A: initial claim, status NOT TESTED.
- ENTRY-B: CLARIFIES ENTRY-A with a newly discovered limitation, status PASS for the clarification only.
- ENTRY-C: DISPUTES one field in ENTRY-B, status BLOCKED pending evidence.

The example is illustrative and does not represent a real repository event.

## Boundary
These rules govern recordkeeping only. They do not grant permission to delete, rewrite, merge, or activate any source artifact or system.