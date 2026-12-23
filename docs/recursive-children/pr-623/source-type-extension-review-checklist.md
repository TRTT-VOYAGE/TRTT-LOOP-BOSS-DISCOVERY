# Source Type Extension Review Checklist

**Parent PR:** #623
**Parent merge commit:** `2d5d2b589b844aa756dc52356d6d351d7baef030`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Provide a bounded review process before adding a source type to the evidence registry.

## Review checklist
- Is the proposed source a distinct provider object rather than a duplicate label?
- Is its identity stable and unambiguous?
- Can an immutable revision or equivalent integrity reference be recorded?
- Are minimum fields and optional fields clearly separated?
- Are access limitations, privacy risks and retention constraints documented?
- Does the type overlap an existing type or require a subtype?
- Are historical interpretation and deprecation behavior defined?
- Is there a testable example that contains no secrets or personal data?
- Is the proposed addition supported by a documented change rationale?

## Decision outcomes
ACCEPT, ACCEPT_WITH_LIMITATIONS, DEFER, REJECT or NOT_VERIFIED. Each outcome records reviewer, timestamp, rationale and evidence references. A rejected or deferred proposal remains in the history.

## Acceptance criteria
- All checklist items receive an explicit result.
- Duplicate concepts are identified before addition.
- Privacy and provenance requirements are considered.
- Outcomes are evidence-linked and append-only.
- Review acceptance does not validate the underlying source contents.

## Verification boundary
Documentation-only checklist. Automated registry linting and review workflow are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**