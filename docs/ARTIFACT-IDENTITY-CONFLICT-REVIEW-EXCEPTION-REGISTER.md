# Artifact Identity Conflict — Review Exception Register

Parent: PR #402 — Conflict Review Acceptance Matrix

## Purpose
Track exceptions that prevent a conflict review from meeting its acceptance criteria. Exceptions remain visible until resolved or formally accepted by an authorized reviewer.

## Exception fields
- Exception ID:
- Related decision/test/review IDs:
- Opened at (UTC):
- Reported by:
- Exception category:
- Description:
- Affected evidence or claim:
- Impact and scope:
- Status: OPEN / BLOCKED / MITIGATED / ACCEPTED / CLOSED
- Owner:
- Resolution evidence:
- Reviewed by and timestamp:
- Linked successor exception (if any):

## Categories
- MISSING_EVIDENCE
- RETRIEVAL_FAILURE
- PROVENANCE_UNKNOWN
- TIMESTAMP_CONFLICT
- DIGEST_MISMATCH
- IDENTITY_COLLISION
- UNRESOLVED_REVIEW
- POLICY_OR_PERMISSION_BLOCK

## Operating rules
1. Do not remove an exception because it is old, inconvenient, or duplicated.
2. Suspected duplicates are linked, not silently merged.
3. A mitigation is not a resolution; record both states distinctly.
4. Closing an exception requires evidence and an accountable reviewer.
5. Reopening or correcting an exception creates a linked append-only event.
6. Never label an exception resolved solely because a PR or issue was closed.

## Synthetic example
- Exception ID: EXAMPLE-0001
- Category: PROVENANCE_UNKNOWN
- Status: BLOCKED
- Description: The available digest has no independently verified producer context.
- Resolution evidence: NOT TESTED

Synthetic example only; it is not a real repository finding.

This register is documentation-only. It does not authorize deletion, source mutation, or runtime activation.