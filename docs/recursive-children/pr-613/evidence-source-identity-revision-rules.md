# Evidence Source Identity and Revision Rules

**Parent PR:** #613
**Parent merge commit:** `ca88e579f4fd56570287793b0cad9c334339bb9e`
**Child position:** 1 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Specify how an evidence source is identified and how the exact revision observed by a decision record remains reproducible. This document refines source identity and revision handling; it does not implement a crawler or evidence store.

## Canonical identity
Each source record SHOULD include:
- `source_id`: stable identifier for the logical source.
- `source_type`: repository_file, pull_request, commit, workflow_run, issue, release, or external_document.
- `canonical_uri`: canonical source location without tracking parameters where safe to remove them.
- `repository_full_name`: owner/repository when the source is hosted in a repository.
- `path_or_resource_id`: exact path or platform resource identifier.
- `source_revision`: immutable commit SHA, release identifier, or provider revision when available.
- `observed_at`: UTC timestamp for when the source was inspected.
- `content_digest`: optional cryptographic digest where the content can lawfully and safely be captured.

## Revision rules
1. Prefer immutable commit or version identifiers over mutable branch, tag, or latest URLs.
2. A mutable URL MAY be retained for navigation, but MUST be paired with the immutable revision actually reviewed when available.
3. A missing immutable revision MUST be labelled NOT VERIFIED; it MUST NOT be silently represented as reproducible.
4. A later source revision creates a new evidence observation. It does not overwrite the earlier observation.
5. A changed digest or changed revision requires a new observation linked to the prior source record.

## Source integrity and privacy
- Store references and minimal metadata; do not copy credentials, tokens, private personal records, or restricted source contents into public evidence.
- External sources must record publisher/domain and observed date.
- Unreachable, deleted, permission-denied, or ambiguous sources retain their last known reference and receive an explicit status.
- A digest proves byte identity only; it does not prove truth, authority, completeness, or authorization.

## Acceptance criteria
1. Every evidence observation has a stable source identity and observation timestamp.
2. Immutable revisions are recorded whenever the provider exposes them.
3. Missing revisions and inaccessible sources are explicitly labelled.
4. Re-observation appends a new record instead of mutating history.
5. No field or digest is described as proof of Owner authorization.

## Verification boundary
Documentation-only specification. Schema validation, source capture, digest calculation, storage, and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**