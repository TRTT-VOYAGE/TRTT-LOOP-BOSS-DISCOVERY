# Spider Web Evidence — Claim Boundary Matrix

Parent: PR #301 — Evidence Review Checklist

This matrix separates what the offline artifact verifier can establish from claims that require independent evidence.

| Claim | Offline verifier can establish it? | Evidence required beyond digest check | Safe reporting language |
|---|---|---|---|
| Selected file byte count matches supplied metadata | YES | Verifier result and exact input file | "Observed byte count matches supplied evidence." |
| Selected file SHA-256 matches supplied metadata | YES | Verifier result and exact input file | "Observed digest matches supplied SHA-256." |
| Named person or system produced the file | NO | Authenticated signing key, trusted identity binding, and signature verification | "Producer identity NOT TESTED." |
| Registry contents are factually true | NO | Independent authoritative source checks | "Source truth NOT TESTED." |
| Registry contents are current | NO | Timestamped authoritative source observation and freshness policy | "Source freshness NOT TESTED." |
| Files cannot be changed after review | NO | Separately governed immutable/WORM retention and access audit | "Immutable retention NOT TESTED." |
| Live repository discovery occurred | NO | Separately authorized live run with auditable execution evidence | "Live discovery NOT TESTED." |
| A workflow or deployment ran | NO | Exact workflow/deployment run record and verified result | "Execution NOT TESTED." |

## Reporting rules

1. Never promote a NOT TESTED claim to PASS because hashes match.
2. Keep the exact artifact paths, byte counts, digests, CLI exit code, and review timestamp together.
3. Preserve failed evidence and add a new review record; do not rewrite the prior record.
4. Distinguish technical integrity from authenticity, truth, freshness, and retention.
5. If required independent evidence is unavailable, report BLOCKED or NOT TESTED.

## Safety boundary

This matrix is guidance only. It does not authorize network requests, crawler execution, GitHub API writes from the verifier, workflow dispatch, GPU, LOOP, deployment, secret access, or cross-repository mutations.
