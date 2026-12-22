# Spider Web Offline Evidence Review Record Template

Parent: PR #301 — Evidence Review Checklist

Copy this template into the append-only operations history for each review. Do not overwrite an earlier review record; add a new dated entry.

## Review identity

- Review record ID:
- Reviewer:
- Review timestamp (UTC):
- Repository and commit:
- CLI version/commit:
- Command invocation:

## Evidence inputs

| Artifact | Supplied path | Expected SHA-256 | Observed SHA-256 | Expected bytes | Observed bytes |
|---|---|---|---|---:|---:|
| Source registry | | | | | |
| JSON snapshot | | | | | |
| HTML snapshot | | | | | |

## Execution result

- Exit code:
- stdout capture location:
- stderr capture location:
- Overall outcome: PASS / FAIL / NOT TESTED / BLOCKED
- Per-artifact outcome:
  - Source registry:
  - JSON snapshot:
  - HTML snapshot:

## Claims deliberately not inferred

Mark each as NOT TESTED unless separate evidence supports it:

- [ ] Producer identity/authenticity
- [ ] Source repository metadata truth
- [ ] Source freshness at review time
- [ ] Immutable or tamper-resistant retention
- [ ] Live crawling or network discovery
- [ ] Authorization for deployment or cross-repository writes

## Follow-up and preservation

- Failure details / issue link:
- Follow-up owner:
- Follow-up status:
- Original evidence retained at:
- Prior review record preserved: YES / NO

A successful SHA-256 comparison verifies byte agreement against the supplied metadata only. It does not prove who produced the evidence, whether the source data is true/current, or whether the files are immutable.
