# Source Integrity Exception Handling

**Parent PR:** #615
**Parent merge commit:** `c1d0ee4daeb2e0f26513d13080e6dd7e06f3452c`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define how evidence records preserve uncertainty when a source becomes unavailable, changes unexpectedly, redirects, or cannot be tied to an immutable revision.

## Exception categories
- SOURCE_UNAVAILABLE — provider or resource cannot be reached.
- ACCESS_DENIED — current reviewer lacks access.
- SOURCE_DELETED — provider confirms removal.
- REVISION_MISMATCH — observed revision differs from the recorded revision.
- REDIRECT_CHANGED — canonical destination changed.
- CONTENT_DIGEST_MISMATCH — available content does not match the recorded digest.
- REVISION_UNAVAILABLE — provider exposes no immutable revision.
- SOURCE_AMBIGUOUS — identity cannot be resolved confidently.

## Handling procedure
1. Preserve the original evidence observation and reference.
2. Append an exception event with category, observed_at, reviewer/source context and attempted verification method.
3. Record whether the issue affects identity, availability, integrity, or interpretation.
4. Do not replace the original source URI or revision with a new one.
5. If a replacement source is located, create a new evidence observation and link it to the earlier record.
6. Downgrade affected claims to NOT VERIFIED or BLOCKED until evidence is restored or independently corroborated.

## Acceptance criteria
1. Each exception is explicit and timestamped.
2. Earlier observations remain intact.
3. Replacement sources receive new identities/revisions.
4. A missing source is never treated as proof that the original claim was false or true.
5. Exception resolution is itself append-only.

## Verification boundary
Documentation-only procedure. Monitoring, automatic redirect detection, digest comparison and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**