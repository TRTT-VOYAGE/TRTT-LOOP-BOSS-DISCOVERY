# Spider Web Artifact Verification CLI

## Purpose

`control_plane.spider_web_verify` is a local, read-only command-line interface for checking the SHA-256 evidence emitted by the offline Spider Web snapshot exporter.

It checks three caller-selected files:

- the source registry JSON;
- the exported JSON snapshot;
- the exported HTML snapshot.

The CLI does not discover repositories, fetch URLs, call GitHub APIs, start workflows, modify repositories, or deploy anything.

## Requirements

- Python 3.10 or newer.
- Run the command from the repository root so the `control_plane` package is importable.
- Have the evidence JSON and all three artifact files available locally.

## Command

```bash
python -m control_plane.spider_web_verify \
  --evidence path/to/export-summary.json \
  --registry path/to/registry.json \
  --json-snapshot path/to/snapshot.json \
  --html-snapshot path/to/index.html
```

The `--evidence` argument accepts either the complete JSON summary returned by the exporter or the nested `artifact_evidence` object saved as JSON. The other three arguments identify the exact local files to verify.

## Results and exit codes

- **Exit 0:** verification succeeded. A JSON result is printed to standard output with `valid: true` and per-file byte counts and SHA-256 digests.
- **Exit 2:** evidence could not be read or validated, a selected file could not be read, or its path, byte length, or digest did not match. A JSON error result is printed to standard error.

A successful result means only that the selected file bytes match the supplied evidence record. SHA-256 does not authenticate who produced the evidence, prove that the registry's claims are true or current, or make files immutable.

## Safe operating procedure

1. Obtain the exporter summary and the three files from the same export set.
2. Keep the evidence file and artifacts unchanged while verification runs.
3. Run the command from the repository root with explicit paths.
4. Preserve the JSON output alongside the export as review evidence.
5. If verification fails, retain the original files and investigate; do not overwrite the evidence to force a pass.

## Scope boundary

This tool is offline and read-only with respect to the supplied evidence and artifact files. It does not activate the Spider Web crawler or any LOOP/GPU system. Network access, live discovery, GitHub writes, workflow dispatch, cross-repository operations, authentication, deployment, and production execution are outside its scope and require separate authorization.

## Evidence input validation contract

The verifier treats the evidence document as untrusted input. It validates the
metadata before reporting a successful result:

| Input | Required contract | Failure behavior |
|---|---|---|
| Algorithm | Must be exactly `sha256` | Verification fails |
| Generation timestamp | Must be a parseable, timezone-aware ISO-8601 string | Verification fails |
| Artifact records | Must include source registry, JSON snapshot and HTML snapshot records | Missing or malformed records fail |
| Caller-selected path | Each recorded path must exactly match the corresponding caller-supplied path | A mismatch fails before that artifact path is opened |
| Byte length | Must equal the selected file's actual byte length | Verification fails |
| Digest | Must equal the SHA-256 digest recomputed from the selected file bytes | Verification fails |

The CLI reports input or verification failures with exit code `2` and a JSON
error object on standard error. A successful verification reports
`valid: true` on standard output. These results establish byte-level agreement
with the supplied evidence only; they do not authenticate the evidence
producer or establish the truth or freshness of the registry data.


## Machine-readable output examples

Successful verification writes a JSON object to standard output. A representative shape is:

```json
{
  "algorithm": "sha256",
  "checks": {
    "html_snapshot": {"bytes": 4096, "sha256": "<64-character digest>", "valid": true},
    "json_snapshot": {"bytes": 2048, "sha256": "<64-character digest>", "valid": true},
    "source_registry": {"bytes": 1024, "sha256": "<64-character digest>", "valid": true}
  },
  "valid": true
}
```

The byte counts and digest strings above are illustrative placeholders, not evidence from a real export.

For a verification failure, the CLI writes a JSON error object to standard error and exits with code `2`:

```json
{
  "error": "json_snapshot SHA-256 mismatch",
  "valid": false
}
```

The exact error text depends on the failed input. Capture standard output, standard error, and the process exit code separately when preserving review evidence. Never convert an error result into a success record by editing the supplied evidence.
