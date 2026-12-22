# Spider Web Verifier CLI — Result Field Reference

Parent: PR #300 — CLI Machine-Readable Output Examples

## Success result

The verifier emits a JSON result on standard output. Review the actual output from the installed revision; this reference describes the stable concepts rather than promising optional fields.

| Field/concept | Meaning | Review note |
|---|---|---|
| `valid` | Overall verification outcome | Must be boolean true for a successful verification |
| `algorithm` | Digest algorithm identifier | Current evidence uses SHA-256 |
| `checks` | Per-artifact verification results | Inspect source registry, JSON snapshot, and HTML snapshot individually |
| `bytes` | Observed byte count for the selected file | Compare with supplied evidence metadata |
| `sha256` | Digest of observed file bytes | Compare with supplied digest; this is not producer authentication |

## Failure result

Input and evidence failures use a machine-readable error result on standard error and a nonzero exit status (documented exit code 2). Preserve the exact error text and status. Do not parse a failure stream as a success result.

## Reviewer procedure

1. Capture stdout, stderr, and exit status separately.
2. Parse only the stream appropriate to the exit status.
3. Confirm every expected artifact is represented in the success result.
4. Retain the original evidence and command invocation.
5. Record any unexpected field or schema change as NOT TESTED until investigated.

## Limitations

This reference does not define a cryptographic signature format, authenticated producer identity, immutable storage, or a source-freshness guarantee. It does not activate network discovery, crawling, GPU, LOOP, deployment, or repository mutation.
