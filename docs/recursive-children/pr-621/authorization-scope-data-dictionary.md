# Authorization Scope Data Dictionary

**Parent PR:** #621
**Parent merge commit:** `682a028fcac9b39588f8ad8a9d831afe7640a6a0`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define the meaning of the scope fields in an authorization record so that two reviewers do not interpret the same authorization differently.

## Field semantics
- `scope_inclusions`: explicit set of permitted operations and resources.
- `scope_exclusions`: explicit set of prohibited operations or resources; exclusions take precedence.
- `action_verb`: one normalized operation, not a broad project goal.
- `target_resource`: canonical repository/service/resource identity.
- `constraints`: conditions that must remain true during execution.
- `valid_from` and `expires_at`: inclusive start and exclusive expiry boundary, both timezone-aware.
- `single_use`: indicates whether one successful execution consumes the authorization.
- `actor_identity`: stable identity of the executing person or service.
- `authority_evidence_ref`: immutable source reference for the instruction.

## Normalization rules
1. Resource identifiers must be canonical and unambiguous.
2. Wildcards are prohibited unless their exact expansion and risk are separately reviewed.
3. An omitted field is not interpreted as unlimited scope.
4. Conflicting inclusion and exclusion entries resolve to exclusion.
5. Relative time phrases must be converted to explicit timestamps before validation.
6. Scope changes require a new authorization record.

## Acceptance criteria
1. Each field has one documented interpretation.
2. Omitted values never expand permissions.
3. Exclusions override inclusions.
4. Time boundaries are explicit and timezone-aware.
5. Normalization does not grant authority beyond the source instruction.

## Verification boundary
Documentation-only data dictionary. Parser, normalization logic and authorization enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**