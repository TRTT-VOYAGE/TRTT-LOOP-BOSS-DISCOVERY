# Spider Web Verifier CLI — Stream Capture Contract

Parent: PR #300 — CLI Machine-Readable Output Examples
Integration base: `main`

## Purpose

This note defines how an operator should capture the verifier CLI's machine-readable result without mixing standard output, standard error, and process status.

## Capture procedure

Run the command from the repository root and preserve each channel independently:

```bash
python -m control_plane.spider_web_verify \
  --evidence path/to/export-summary.json \
  --registry path/to/registry.json \
  --json-snapshot path/to/snapshot.json \
  --html-snapshot path/to/index.html \
  > verification.stdout.json \
  2> verification.stderr.json
status=$?
printf '%s\n' "$status" > verification.exit-code
```

The example is a shell procedure. The output filenames are operator-selected local files, not repository artifacts produced by the CLI itself.

## Interpretation

- Exit code `0`: the CLI reports successful byte-level verification.
- Exit code `2`: the CLI reports an input or verification failure; inspect the JSON error on standard error.
- Any other exit code: preserve the raw result and investigate the invocation/runtime failure; do not relabel it as PASS.

Do not concatenate stdout and stderr before parsing. Do not discard the exit code. Keep the original inputs unchanged while investigating a failure.

## Evidence boundary

A successful digest comparison does not authenticate the producer, establish source truth or freshness, or make the files immutable. This procedure does not enable crawling, network access, GitHub API calls from the tested code, GPU, LOOP, deployment, or cross-repository writes.
