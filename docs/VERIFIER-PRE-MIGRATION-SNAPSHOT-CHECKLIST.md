# Verifier Pre-Migration Snapshot Checklist

Parent: PR #344 — Verifier Migration Readiness Gate

## Checklist
- [ ] Source and target revisions are pinned.
- [ ] Existing evidence records are inventoried.
- [ ] Schema versions and compatibility constraints are recorded.
- [ ] Current test baseline is captured.
- [ ] Backup/snapshot location and access policy are documented.
- [ ] Integrity digests are recorded for snapshot artifacts.
- [ ] Restore procedure is reviewed without altering production data.
- [ ] Owner go/no-go decision is recorded.

## Status discipline
A checklist item is PASS only with a reference. Use NOT TESTED where no run exists and BLOCKED where access or prerequisites are missing.

## Boundary
Planning artifact only; no migration or backup operation is performed.