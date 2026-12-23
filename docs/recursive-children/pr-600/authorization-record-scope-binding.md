# Authorization Record Scope Binding

**Parent PR:** #600
**Parent merge commit:** `49f8b428390b22c3ad8822182694d469328878b1`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define the minimum record needed to bind an explicit Owner authorization to one actor, action, target resource and bounded scope. This is a proposed record format, not a live authorization system.

## Required fields
- `authorization_id`: stable unique identifier.
- `authorizer_identity`: verified Owner identity or approved authority reference.
- `actor_identity`: person or service expected to perform the action.
- `action_verb`: precise operation being authorized.
- `target_resource`: repository, service, record or external target.
- `scope_inclusions`: exact allowed resources and operations.
- `scope_exclusions`: explicit prohibited or out-of-scope actions.
- `constraints`: required checks, review gates, safety boundaries and expected side effects.
- `issued_at`: timestamp with timezone.
- `valid_from` and `expires_at`: validity window.
- `single_use`: whether authorization is consumed after one execution.
- `authority_evidence_ref`: immutable reference to the Owner instruction.
- `status`: PROPOSED, ACTIVE, EXPIRED, REVOKED, CONSUMED, or NOT VERIFIED.

## Scope binding rules
1. Authorization applies only to the named actor, action and target.
2. Any material change in target, operation, scope, or constraints requires a new authorization record.
3. Unspecified actions are not implicitly included.
4. Broad language does not override platform safeguards or repository-specific restrictions.
5. Never place tokens, passwords, private keys or other secrets in the record.
6. If authorizer identity or instruction provenance cannot be verified, status remains NOT VERIFIED.

## Acceptance criteria
1. Every authorization is bounded by actor, action, target and validity window.
2. Inclusion and exclusion scopes are explicit.
3. Authority evidence is revision-aware and traceable.
4. Secrets are excluded.
5. Authorization status is not inferred from silence or unrelated actions.

## Verification boundary
Documentation-only specification. Identity verification, authorization storage, expiry enforcement and runtime controls are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**