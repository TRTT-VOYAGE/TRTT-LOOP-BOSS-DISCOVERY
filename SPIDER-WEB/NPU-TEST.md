# KING-NPU Test — Five-Repository Connectivity Pilot

**Owner:** ABU TAHER — ASHES KING  
**Observed:** 2026-12-19 UTC  
**Purpose:** document read-only GitHub repository metadata connectivity and evidence triage for five public repositories.

## Terminology

The canonical DR-DK architecture calls this role **KING-NPU**: fast evidence triage, pattern checks, contradiction detection and next-check recommendations. It is a conceptual reasoning/triage role—not dedicated NPU hardware, a network accelerator or an autonomous approval authority.

## Probe contract

The repeatable probe performs two separate read-only GitHub REST API requests per repository:

1. `GET /repos/{owner}/{repo}` — validates canonical identity, stable repository ID, public visibility, non-archived status, default branch and language metadata.
2. `GET /repos/{owner}/{repo}/commits?per_page=1` — validates a latest-commit record, full commit SHA, author/committer metadata and timestamps. Both timestamps must parse as ISO-8601 values with an explicit UTC offset; malformed or timezone-naive values are rejected as `INCOMPLETE_COMMIT_METADATA`.

A repository is labelled `CONNECTED_METADATA_ONLY` only when both responses return HTTP 200 and are structurally valid. Any other HTTP status is rejected even when its body looks valid. HTTP/API failures, malformed responses, private repositories, archived repositories and incomplete commit metadata receive distinct non-PASS states.

## Five-repository pilot

The public-only manifest is `SPIDER-WEB/pilot-manifest.json`. It contains the same five public repository identities documented in the historical pilot inventory. Private repository identifiers and metadata must never be added.

Historical connected GitHub integration evidence reported valid repository and latest-commit JSON for all five pilot repositories on 2026-12-19. That historical evidence is not a claim that this revised Python probe has been executed.

## Repeat the probe

```bash
python3 SPIDER-WEB/npu_probe.py --manifest SPIDER-WEB/pilot-manifest.json
```

The script uses unauthenticated public GET requests only. It does not clone, push, dispatch workflows, write to GitHub, inspect private repositories or test application/runtime health.

## Verification status

- Source change: implemented on the T-43 feature branch; GitHub read-back PASS for all four changed files.
- Offline synthetic tests: **PASS** in the T-43 exact-head GitHub Actions run; the GUP Spider Web Quality Gates workflow ran `python -m unittest discover -s tests -v`.
- T-43 exact-head GitHub Actions: **PASS** — GUP Spider Web Quality Gates (run `50511460224`), Master Trigger Partitioner (run `50511460131`), Child PR SHA Integrity (run `50511460107`); all associated with head `aa110d6dbf9b5140c7bc2eedc2b54ea96420d9be`.
- T-44 adds negative tests for non-200 repository and commit API responses.
- T-45 adds offline negative tests for malformed and timezone-naive author/committer timestamps; the exact-head CI result for this change is recorded in its Child PR after workflows complete.
- Live API execution of the revised script: **NOT RUN**.
- Application/runtime health, deployment, clone/push and cross-repository writes: **NOT TESTED**.
- KING-NPU remains a metadata evidence-triage role, not hardware or autonomous approval authority.
