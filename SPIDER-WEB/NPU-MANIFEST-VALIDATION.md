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

## Integration boundary

This is a separately testable validation module. The existing CLI integration
is intentionally not changed in this PR, avoiding overlap with the open T-48
aggregate-report change. A later integration change can call this validator
from the CLI manifest-loading path.

## Tests

`tests/test_npu_manifest.py` covers valid input, malformed root/scope/list,
duplicate names, malformed repository names, private/archived entries, and
deterministic multi-error reporting. Tests are offline and synthetic.
