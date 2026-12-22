# Spider Web Evidence Review Checklist

Use this checklist when reviewing an offline Spider Web export. It is a review aid, not an automated approval or a claim that source data is true.

## 1. Identify the evidence set

- [ ] Record the source registry file and its repository/commit origin, if independently known.
- [ ] Keep the exporter summary, source registry, JSON snapshot, and HTML snapshot together.
- [ ] Record the exact local paths supplied to the verifier.
- [ ] Preserve the original files before investigating a failed verification.

## 2. Run the read-only verifier

From the repository root:

```bash
python -m control_plane.spider_web_verify \
  --evidence path/to/export-summary.json \
  --registry path/to/registry.json \
  --json-snapshot path/to/snapshot.json \
  --html-snapshot path/to/index.html
```

- [ ] Confirm the command exits with code 0.
- [ ] Retain the JSON result and confirm all three artifact checks report valid.
- [ ] If it exits with code 2, retain stderr and investigate the original inputs; do not edit evidence merely to obtain a pass.

## 3. Interpret the result correctly

A successful result supports only byte-level agreement between the selected files and the supplied evidence metadata.

- [ ] Do not treat SHA-256 as proof of who created the evidence.
- [ ] Do not treat a matching digest as proof that repository metadata is true or current.
- [ ] Do not describe the files as immutable; preserve them using a separately governed storage process if required.
- [ ] Do not infer that live crawling, network discovery, GPU, LOOP, deployment, or cross-repository writes were performed.

## 4. Record the review outcome

Use explicit labels:

- **PASS:** the selected file bytes match the supplied byte counts and SHA-256 digests.
- **FAIL:** a required file is missing, its path differs, its byte count differs, or its digest differs.
- **NOT TESTED:** producer identity, source truth, source freshness, immutable retention, and live discovery were not independently tested by this verifier.
- **BLOCKED:** the reviewer cannot access the original evidence set or required source context.

Record the reviewer, review timestamp, exact evidence paths, CLI exit code, and any follow-up action in the project's append-only operations history.

## Scope boundary

This checklist does not authorize network access, GitHub API writes, workflow dispatch, crawler activation, GPU/LOOP activation, authentication, deployment, or production execution.
