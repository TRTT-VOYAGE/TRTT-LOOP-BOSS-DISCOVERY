# Source Type Registry Versioning

**Parent PR:** #623
**Parent merge commit:** `2d5d2b589b844aa756dc52356d6d351d7baef030`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how the source-type registry evolves without changing the meaning of historical evidence records.

## Versioning rules
1. Every registry release has a stable registry_version and effective_at timestamp.
2. Existing source_type identifiers are immutable; semantic changes require a new identifier.
3. A deprecated type remains resolvable for historical records and points to its successor, if any.
4. A registry update records the change rationale, authorizing reference, affected types and compatibility impact.
5. Evidence records pin the registry_version used at classification time.
6. Unknown identifiers remain UNKNOWN/UNCLASSIFIED; they are not guessed into a known type.

## Compatibility
A consumer must be able to interpret older registry versions or explicitly report that the version is unsupported. Migration creates a new classification event and never rewrites the original evidence record.

## Acceptance criteria
- Registry versions are immutable and traceable.
- Historical type meanings remain discoverable.
- Deprecation does not erase identifiers.
- Reclassification creates a linked new event.
- No registry update grants authority or changes source truth.

## Verification boundary
Documentation-only versioning policy. Registry service, migration tooling and compatibility tests are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**