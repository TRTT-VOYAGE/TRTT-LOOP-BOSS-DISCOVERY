# Reserved Action Classification Decision Tree

**Parent PR:** #629
**Parent merge commit:** `1f7d3b6a0bc9286f78e41484998f86fdad2cae14`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Provide a conservative decision sequence for classifying a proposed action against the reserved-action taxonomy.

## Decision sequence
1. Does the action change access, credentials, visibility, security policy or data exposure? If yes, classify OWNER-RESERVED.
2. Does it delete, rewrite, publish, deploy, spend, message externally or create a binding commitment? If yes, classify OWNER-RESERVED unless a narrower explicit delegation exists.
3. Is the target, actor, scope or side effect unclear? If yes, BLOCKED / NOT VERIFIED.
4. Does the repository or service impose stricter rules? If yes, apply the stricter rule.
5. Is the action read-only or a bounded PR workflow within documented delegation? It may be ROUTINE-DELEGATED, subject to all required platform gates.
6. If classification remains ambiguous, stop and escalate rather than infer permission.

## Required record
Record action, target, actor, scope, classification, decision rationale, delegation reference, repository policy references, side effects and assessment timestamp.

## Acceptance criteria
- Decision order is explicit and conservative.
- Unclear side effects stop execution.
- Repository-specific restrictions take precedence.
- Classification is separate from platform permission.
- The decision record is append-only.

## Verification boundary
Documentation-only decision tree. Automated action classification is NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**