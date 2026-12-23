# Owner-Reserved Action Taxonomy

**Parent PR:** #599
**Parent merge commit:** `97e147233b620be3ead8b13e84a4333f6eff2109`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Provide a clear taxonomy for actions that must remain under explicit human Owner authority. The taxonomy is a governance reference, not a grant of platform permission.

## Reserved action families
The following categories require explicit, scope-specific Owner authorization before execution:
1. **Destructive repository changes:** deleting repositories, branches, tags, releases, issues, records, or historical evidence; force-pushing or rewriting shared history.
2. **Access and security changes:** changing collaborators, teams, permissions, secrets, credentials, security policies, rulesets, or branch protections.
3. **Production operations:** deploying, publishing, releasing, activating live integrations, running network-capable crawlers, or changing production configuration.
4. **Financial or legal commitments:** creating charges, purchases, subscriptions, contractual statements, legal filings, or external commitments.
5. **Identity and public representation:** changing ownership, founder attribution, account identity, official statements, or claims of partnership/endorsement.
6. **Data movement and disclosure:** exporting private data, moving confidential records across boundaries, or publishing non-public material.
7. **Irreversible external actions:** sending messages at scale, notifying third parties, or submitting external forms with binding effect.

## Non-reserved routine work
Routine read-only inspection, documentation drafting, bounded branch changes, PR creation, test execution in a safe environment, and eligible PR merge may be delegated under a separate explicit workflow. Such delegation never overrides GitHub-required reviews, checks, permissions, or security controls.

## Classification rules
- If an action is ambiguous or spans multiple categories, classify it as reserved.
- A broad project mandate is not automatically authorization for every reserved action.
- Authorization must identify the action, target, scope, time boundary and constraints.
- A refusal, silence, emoji, or unrelated approval is not evidence of authorization.

## Acceptance criteria
1. Every listed category has an explicit scope boundary.
2. Routine work is separated from reserved actions.
3. Ambiguous actions default to reserved.
4. Platform-enforced controls remain mandatory.
5. No category description is represented as an active permission grant.

## Verification boundary
Documentation-only taxonomy. Policy enforcement and runtime action classification are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**