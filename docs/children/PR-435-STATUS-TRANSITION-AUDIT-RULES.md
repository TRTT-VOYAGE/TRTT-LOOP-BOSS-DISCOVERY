# Status Transition Audit Rules

BISMILLAH FIRST. TRUTH ALWAYS. DELETION ZERO.

## Lineage
Parent: PR #435 (merged). Second of exactly two distinct child nodes.

## Permitted transitions
TODO may move to NOT TESTED, BLOCKED, FAIL, or PASS only with corresponding evidence. BLOCKED may move after the blocking dependency is resolved and recorded. NOT TESTED may move only after a real test is performed. FAIL may move to PASS only after a corrective successor and successful re-test.

## Audit requirements
Record old status, new status, reason, evidence, commit SHA, reviewer, timestamp, and successor link. Never edit the original status in place. Workflow success does not automatically change artifact-level status.

## Integrity
Reject transitions supported only by narrative claims. Preserve failed and incomplete states.

## Scope
Offline governance documentation only.