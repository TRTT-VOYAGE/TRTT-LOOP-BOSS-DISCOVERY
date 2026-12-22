# Evidence Sufficiency Claim Tier Matrix

Parent: PR #326 — Evidence Sufficiency Rubric

| Claim tier | Example claim | Minimum evidence | What it does not establish |
|---|---|---|---|
| Byte integrity | Digest matches supplied digest | Exact bytes and independent digest computation | Producer identity |
| Artifact identity | Retrieved object matches recorded identity | Stable ID/path plus digest/size | Source truth |
| Producer authenticity | Artifact came from trusted producer | Verified identity/signature chain | Content accuracy |
| Source accuracy | Source supports the stated fact | Authoritative source and reproducible method | Future freshness |
| Freshness | Observation meets a defined age threshold | Timestamp and explicit threshold | Permanent validity |
| Custody | Artifact remained controlled | Audited retention and access controls | Truth of source content |

## Decision rule
A conclusion must not exceed the strongest fully evidenced tier relevant to that claim. Mark missing tiers NOT TESTED.

## Boundary
The matrix classifies claim scope; it is not evidence itself.