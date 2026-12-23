# Action Preflight Checklist and Examples

**Parent PR:** #620
**Parent merge commit:** `46c1c6f72450e6fd323c7eb361e7646ce379ea8d`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Turn the routine-versus-reserved decision matrix into a consistent pre-execution checklist.

## Checklist
Before acting, record:
- exact requested outcome and operation;
- target repository, service or resource;
- actor expected to perform the operation;
- scope inclusions and exclusions;
- active delegation reference and validity;
- reserved-action category review;
- data sensitivity and privacy boundary;
- expected automatic side effects;
- required reviews, checks and permissions;
- rollback or recovery considerations;
- final classification and evidence.

## Worked examples
**Example A — Documentation PR:** one new Markdown file, no deletions, correct parent lineage, exact-head CI PASS, no unresolved review threads. Classification may be ROUTINE_DELEGATED if the repository and delegation permit it.

**Example B — Change repository visibility:** classification OWNER_AUTHORIZATION_REQUIRED because it changes public/private exposure.

**Example C — Merge triggers Pages deployment:** classify the PR itself and separately assess the deployment side effect. If deployment is not authorized or the effect is unknown, stop and mark BLOCKED.

**Example D — Missing required CI:** BLOCKED. Do not bypass the missing check, even when the diff is documentation-only.

## Acceptance criteria
1. Checklist captures target, scope, authority and side effects.
2. Examples distinguish action classification from platform permission.
3. Missing evidence produces NOT VERIFIED or BLOCKED.
4. No checklist item implies automatic approval.
5. Completed preflight records remain append-only.

## Verification boundary
Documentation-only checklist. Automated preflight enforcement is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**