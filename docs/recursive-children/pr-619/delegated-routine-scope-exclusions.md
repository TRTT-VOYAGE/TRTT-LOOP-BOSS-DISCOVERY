# Delegated Routine Scope Exclusions

**Parent PR:** #619
**Parent merge commit:** `80268f1d7b4dd4f72d6f738ce78007fb729e56ec`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Clarify the limits of routine delegated work so an action does not become authorized merely because it resembles an allowed workflow.

## Routine-scope exclusions
Unless separately and explicitly authorized, routine delegation excludes:
- repository, branch, tag, release, issue or evidence deletion;
- force-pushes, history rewrites or destructive resets;
- permission, collaborator, team, secret, ruleset or branch-protection changes;
- production deployment, release publication or activation of live integrations;
- external financial, legal or contractual commitments;
- public disclosure of private data, personal records or confidential research;
- mass messaging or third-party submissions with external effect;
- actions that bypass required review, status checks, signed-commit policies or platform controls.

## Stop conditions
Stop and report BLOCKED when the target or scope is unclear, a required check is unavailable, the expected side effect is unknown, the repository contains stricter rules, or the action crosses a privacy/security boundary.

## Acceptance criteria
1. Exclusions are explicit and additive.
2. Similarity to a routine task does not extend delegation.
3. Platform-enforced controls remain mandatory.
4. Unknown side effects cause a stop pending verification.
5. Any expansion requires a separately recorded authority reference.

## Verification boundary
Documentation-only boundary. Automated policy enforcement and runtime action gating are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**