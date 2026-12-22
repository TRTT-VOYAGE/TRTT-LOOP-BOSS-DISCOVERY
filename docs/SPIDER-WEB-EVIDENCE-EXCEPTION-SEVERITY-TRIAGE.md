# Evidence Exception Severity Triage Matrix

Parent: PR #313 — Evidence Exception and Escalation Protocol

## Purpose
Prioritize evidence exceptions according to their effect on review reliability, without hiding or deleting lower-severity records.

| Severity | Example | Immediate handling | Review status |
|---|---|---|---|
| Critical | Suspected unauthorized access or secret exposure | Stop affected activity; notify Owner through approved channel | BLOCKED |
| High | Digest mismatch or identity contradiction | Preserve artifacts; suspend dependent PASS claims | FAIL or BLOCKED |
| Medium | Missing required artifact or timestamp | Record gap; request evidence | NOT TESTED |
| Low | Non-material clerical issue | Append amendment record | Review required |

## Triage rules
1. Severity describes response priority, not proof of wrongdoing.
2. Preserve original evidence and exception records.
3. Do not expose secrets in issues, PRs, logs, or comments.
4. Escalate authorization and security concerns to the Owner.
5. Reclassify only through a new dated record with rationale.

## Boundary
This matrix is guidance only. It does not establish an incident-response service or grant access to secrets, networks, GPU, LOOP, or deployment.