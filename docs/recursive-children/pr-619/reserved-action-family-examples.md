# Reserved Action Family Examples

**Parent PR:** #619
**Parent merge commit:** `80268f1d7b4dd4f72d6f738ce78007fb729e56ec`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Illustrate how the reserved-action taxonomy applies to common repository and external operations. Examples are classification guidance, not permissions.

## Examples
| Proposed action | Classification | Reason |
|---|---|---|
| Read repository metadata | Routine, if within delegated scope | Read-only and bounded |
| Create a documentation branch and PR | Routine, if within delegated scope | Reversible review workflow |
| Merge an eligible delegated PR | Routine delegated, subject to all platform gates | Explicit portfolio delegation exists; branch protection still applies |
| Delete a branch or repository | Owner-reserved | Destructive and potentially irreversible |
| Change repository visibility | Owner-reserved | Changes data exposure |
| Change collaborator permissions | Owner-reserved | Access/security boundary |
| Rotate or reveal a secret | Owner-reserved | Credential/security boundary |
| Deploy or publish a production release | Owner-reserved unless separately delegated | Live external effect |
| Run a network-capable crawler | Owner-reserved unless explicitly authorized | External requests and possible load |
| Publish private research or personal records | Owner-reserved and privacy-restricted | Data disclosure boundary |

## Boundary cases
- A PR merge that triggers an automatic deployment remains subject to the deployment boundary; assess the known side effect before merging.
- A documentation change that edits access policy is not routine merely because the file extension is Markdown.
- A read-only API call that exports private data may still be a disclosure action.
- A test that sends external requests is not automatically a safe local test.

## Acceptance criteria
1. Examples explain the reason for classification.
2. Automatic side effects are considered.
3. File type does not determine risk.
4. Ambiguous cases default to reserved or NOT VERIFIED.
5. Examples do not override repository rules or platform safeguards.

## Verification boundary
Documentation-only examples. Automated classification and policy enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**