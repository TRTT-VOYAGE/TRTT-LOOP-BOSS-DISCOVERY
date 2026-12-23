# Decision Rationale Evidence Reference Schema

**Parent PR:** #601
**Parent merge commit:** `e6c4532f86dabcb69607d4e3a7a4deaecd578682`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define a consistent record shape for evidence cited by an Owner decision rationale. This is a documentation contract, not an automated authorization mechanism.

## Required evidence-reference fields
- `evidence_id`: stable identifier unique within the decision record.
- `source_type`: GitHub PR, commit, workflow run, repository file, issue, or external reference.
- `source_uri`: canonical URL or repository path.
- `source_revision`: immutable commit SHA or other source revision when available.
- `observed_at`: timestamp with timezone.
- `claim_supported`: the specific rationale statement supported by this evidence.
- `verification_status`: PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, or TODO.
- `limitations`: known scope or freshness limitations.

## Acceptance criteria
1. Each evidence reference supports a named claim rather than an entire decision by implication.
2. Mutable branch links are paired with an immutable revision when one exists.
3. Missing revisions or inaccessible sources are explicitly labelled; they are never silently treated as verified.
4. Evidence identifiers remain stable when later corrections are appended.
5. The record does not infer Owner authorization from evidence alone.

## Verification boundary
Documentation-only specification. Schema enforcement, runtime validation, and integration are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**
