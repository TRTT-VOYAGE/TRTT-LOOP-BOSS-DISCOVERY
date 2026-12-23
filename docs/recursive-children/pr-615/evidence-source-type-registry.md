# Evidence Source Type Registry

**Parent PR:** #615
**Parent merge commit:** `c1d0ee4daeb2e0f26513d13080e6dd7e06f3452c`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define a controlled vocabulary for evidence source types so records can be interpreted consistently without treating different provider objects as interchangeable.

## Registry
| Source type | Minimum identity fields | Revision evidence |
|---|---|---|
| repository_file | repository, path, ref | commit SHA or blob SHA |
| pull_request | repository, PR number | head SHA and merge commit SHA where present |
| commit | repository, commit SHA | commit SHA |
| workflow_run | repository, run ID, workflow name | head SHA and run attempt |
| issue | repository, issue number | event/timeline reference and observed time |
| release | repository, tag/release ID | target commit SHA |
| external_document | publisher, canonical URI | provider version, publication date, or capture digest |
| dataset | publisher, dataset name, version | immutable dataset version or digest |

## Registry rules
1. The source type describes the provider object, not the truth value of its contents.
2. Required identity fields must be present before a record is considered structurally complete.
3. Optional provider fields must be labelled unavailable rather than fabricated.
4. Unknown types use `OTHER_UNCLASSIFIED` and require a descriptive note.
5. Registry changes are additive; deprecated types remain documented for historical interpretation.

## Acceptance criteria
1. Every listed type has a minimum identity and revision requirement.
2. Missing provider fields remain explicit.
3. Unknown types are not silently mapped to a misleading known type.
4. Registry changes preserve earlier definitions.
5. Source classification does not confer authority or approval.

## Verification boundary
Documentation-only vocabulary. Machine-readable registry, parser, validation tests and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**