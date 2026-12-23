# Routine Delegation Evidence Checklist

**Parent PR:** #630
**Parent merge commit:** `2822d2e99cd6332671092e0dc71ec5ccc524fe95`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define the minimum evidence required to show that a routine action fits an active delegation.

## Evidence checklist
- Exact authority/delegation record and applicable version.
- Actor identity and permitted role.
- Action verb and bounded target.
- Inclusion and exclusion scope.
- Validity window and revocation state.
- Repository-specific policy references.
- Required platform checks, reviews and permissions.
- Expected side effects and any external effect.
- Preflight result with timestamp and evidence links.
- Post-action outcome and read-back evidence, where applicable.

## Assessment outcomes
PASS only when every required dimension is evidenced; FAIL when a required condition is contradicted; NOT VERIFIED when evidence is unavailable; BLOCKED when a mandatory control or dependency prevents execution.

## Acceptance criteria
- Authority and target scope are explicit.
- Platform gates are independently checked.
- Missing evidence never defaults to PASS.
- Side effects are documented before execution.
- Post-action claims are supported by read-back evidence.

## Verification boundary
Documentation-only checklist. Automated delegation evaluation is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**