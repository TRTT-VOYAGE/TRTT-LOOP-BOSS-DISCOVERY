# Source Integrity Control Evidence Matrix

**Parent PR:** #634
**Parent merge commit:** `03fe13b1b6813ce504004efe0bc69ef58255e5d9`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Map each source-integrity control to the evidence needed to demonstrate its operation.

## Control matrix
| Control | Evidence required | Failure outcome |
|---|---|---|
| Stable source identity | Canonical URI and provider object ID | NOT VERIFIED |
| Revision pinning | Immutable commit/version/digest | BLOCKED for revision-sensitive claims |
| Retrieval observation | Timestamp and retrieval method | NOT VERIFIED |
| Digest comparison | Algorithm, expected and observed digest | FAIL on mismatch |
| Redirect handling | Original and resolved URI | NOT VERIFIED if unresolved |
| Access boundary | Permission context and scope | BLOCKED if unauthorized |
| Historical retention | Prior record and append-only event link | FAIL if overwritten |
| Recovery comparison | Old/new revision mapping and rationale | NOT VERIFIED if incomparable |

## Evidence rules
Each control result references the exact test, observation or provider record. A policy statement alone is not operational evidence. Missing evidence is labelled explicitly.

## Acceptance criteria
- Each control has an evidence requirement.
- Failure outcomes are explicit.
- Policy documentation is distinguished from observed operation.
- Historical records remain linked.
- Matrix changes are versioned.

## Verification boundary
Documentation-only matrix. No live integrity controls were exercised.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**