# Authorization Policy Test Fixture Catalog

**Parent PR:** #633
**Parent merge commit:** `f5a37c195e5d686bd6cfbea8af1b75aa9de6e31b`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define a reusable catalogue of synthetic fixtures for testing authorization policy boundaries.

## Fixture families
- ACTOR_SCOPE — matching and mismatching actor identities.
- ACTION_SCOPE — explicitly included, excluded and unlisted actions.
- RESOURCE_SCOPE — exact, sibling and unrelated target resources.
- TIME_WINDOW — not-yet-active, active, exact-expiry and expired records.
- AUTHORITY_PROVENANCE — verified, inaccessible, missing and contradictory sources.
- POLICY_INTERACTION — repository restrictions and platform checks.
- REVOCATION — active, revoked and superseded authorization records.
- REPLAY — first use, identical retry and altered replay.
- AMBIGUITY — wildcards, omitted fields and conflicting inclusions/exclusions.

## Fixture metadata
fixture_id, fixture_version, scenario_family, synthetic_input_ref, expected_outcome, expected_failure_code, rationale and safety_review.

## Rules
Fixtures must be synthetic, deterministic and free of secrets. Expected outcomes are tied to the policy version under test. A fixture result is not proof of production enforcement.

## Acceptance criteria
- All major policy dimensions are represented.
- Fixtures are versioned and reproducible.
- Expected outcomes are explicit.
- Sensitive production data is excluded.
- Test execution status is reported separately.

## Verification boundary
Documentation-only fixture catalog. No executable tests were added or run by this specification.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**