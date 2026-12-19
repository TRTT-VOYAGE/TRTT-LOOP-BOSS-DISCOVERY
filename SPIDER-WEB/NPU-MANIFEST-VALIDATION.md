# KING-NPU Public Pilot Manifest Validation

**T-49 scope:** offline validation contract for public-pilot manifest records.

## Contract

`SPIDER-WEB/npu_manifest.py` exposes
`validate_public_pilot_manifest(manifest)`. It returns an ordered list of
validation errors; an empty list means the manifest satisfies this contract.

The validator requires:
- an object with scope exactly `public_pilot_only`;
- a non-empty repository array;
- each record to be an object with a syntactically valid `owner/repository`
  name (two non-empty path segments, restricted characters);
- repository names to be unique case-insensitively;
- visibility exactly `public`;
- archived exactly `false`.

It performs no network calls, reads no credentials, and does not inspect
repository contents. It does not itself execute or authorize the NPU probe.

## CLI integration

T-50 integrates this validator into the CLI manifest-loading path. The probe
rejects invalid manifests before making any repository or commit API request.
The CLI reports deterministic validation errors and exits with status 2.
Duplicate repository names are compared case-insensitively.

## Tests

`tests/test_npu_manifest.py` covers the validator contract. The CLI integration
tests in `tests/test_npu_probe.py` additionally prove that duplicate names,
malformed repository names, and private entries are rejected before the probe
can make a network request. Tests use synthetic manifests and mocked probes.


## Offline validation command

Run `python SPIDER-WEB/npu_probe.py --validate-only` to validate the
configured manifest without making any GitHub API requests. The command emits
`VALID_MANIFEST` with `VALIDATE_ONLY_NO_NETWORK` mode and keeps runtime health
explicitly `NOT_TESTED`. Invalid manifests retain the existing non-zero
validation exit code.


## Local JSON report output

Use `--output PATH` to write the JSON report to an explicitly selected local
file instead of standard output. The CLI emits a small `REPORT_WRITTEN` receipt
on standard output. File-write failures return exit code 3 and a
`REPORT_WRITE_ERROR` diagnostic. The same output option applies to
`--validate-only`; it does not add network activity.
