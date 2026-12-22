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
