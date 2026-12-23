# Reserved Action Taxonomy Change Control

**Parent PR:** #629
**Parent merge commit:** `1f7d3b6a0bc9286f78e41484998f86fdad2cae14`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Control changes to the reserved-action taxonomy so that new examples or category changes do not silently broaden delegated authority.

## Change record
Each proposal records change_id, taxonomy_version, proposed_change, affected_categories, risk_assessment, compatibility_impact, rationale, evidence_refs, proposer, reviewer, decision and effective_at.

## Change rules
1. Additions are preferred over destructive edits.
2. Existing category meanings remain versioned and historically resolvable.
3. Moving an action from reserved to routine requires explicit authority evidence and impact review.
4. Ambiguous changes default to the more restrictive classification.
5. A taxonomy update does not itself amend the Owner's delegation record.
6. Effective dates and prior versions remain available.

## Acceptance criteria
- Every change has a rationale and review outcome.
- Historical taxonomy versions remain interpretable.
- Relaxations require explicit authority evidence.
- Ambiguity defaults to restriction.
- Taxonomy changes never bypass repository or platform controls.

## Verification boundary
Documentation-only change-control policy. Automated taxonomy versioning and enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**