# Source Integrity Assurance Review Checklist

**Parent PR:** #634
**Parent merge commit:** `03fe13b1b6813ce504004efe0bc69ef58255e5d9`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Provide a reviewer checklist for assessing whether evidence-source integrity claims are supported by observable evidence.

## Checklist
- Is the source identity canonical and unambiguous?
- Is the source revision immutable or otherwise reproducibly identified?
- Are retrieval time and method recorded?
- Is the digest algorithm specified where a digest is used?
- Are redirects and mirrors recorded separately?
- Are access limitations documented?
- Are prior observations retained?
- Are exceptions and mismatches visible?
- Is recovery evidence independently compared?
- Are operational claims limited to controls actually tested?

## Review result
PASS, FAIL, NOT VERIFIED, NOT TESTED or BLOCKED. Every result includes scope, evidence references, reviewer and timestamp.

## Acceptance criteria
- All checklist items have explicit outcomes.
- Unsupported integrity claims are downgraded.
- Exceptions remain visible.
- Review does not imply system certification.
- Reassessments create new records.

## Verification boundary
Documentation-only checklist. No assurance review or runtime test was performed by this document.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**