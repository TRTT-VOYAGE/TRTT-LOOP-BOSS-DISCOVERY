# T-28 — Root/Fork Provenance Audit (Read-only Pilot)

**Owner:** ABU TAHER — TRTT-VOYAGE  
**Prepared by:** DIAMOND KING  
**Observed:** 2026-12-19  
**Status:** PILOT COMPLETE — READ-ONLY; FLEET AUDIT NOT COMPLETE  
**Governing principle:** HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Scope and method

This pilot sampled three GitHub-classified non-fork roots and three GitHub-classified forks from the canonical public inventory:

`SPIDER-WEB/T-27-LIVE-367-PUBLIC-INVENTORY-2026-12-19.json`

For each sample, the audit read the live repository metadata, default-branch head SHA, root README, and conventional root `LICENSE` file where available. Fork metadata was checked for GitHub `parent` and `source` identities. No repository files, settings, branches, or permissions were changed.

This is a small representative pilot, not a statistically complete or exhaustive audit. GitHub's `fork` flag establishes platform classification; it does not prove authorship of every file.

## 2. Root pilot results

| Repository ID | Repository | Default branch / observed HEAD | GitHub license metadata | Pilot finding |
|---:|---|---|---|---|
| 529331693 | [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | `main` / `064f2af0a0f579ae9aec101b77f61f04c1b09541` | `NOASSERTION` / Other | Root LICENSE exists and declares MIT, but scopes the grant to original work authored by Abu Taher or contributors who granted rights; third-party assets/templates/fonts/datasets remain under their respective terms. Preserve this scoped notice; do not broaden it. README visibly identifies TRTT VOYAGE / DR-DK OS and founder context. |
| 1390863032 | [news-automation](https://github.com/TRTT-VOYAGE/news-automation) | `main` / `95e1ba75b4516170fee5ee6968fec4bf316cd50c` | No SPDX license declared | Conventional root `LICENSE` was not found in this check. README describes an RSS/Gemini publishing automation prototype. License and third-party dependency provenance remain unresolved: **SAFE HOLD**; no MIT addition. |
| 1397647593 | [TRTT-VOYAGE-OPEN-SOURCE-CONTRIBUTION](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-OPEN-SOURCE-CONTRIBUTION) | `main` / `80353246835a2247d83a69ca8522cacdc1b4ec01` | No SPDX license declared | Conventional root `LICENSE` was not found in this check. README identifies the TRTT-VOYAGE contribution workspace and its upstream-respect purpose. License and content provenance remain unresolved: **SAFE HOLD**; no MIT addition. |

## 3. Fork pilot results

| Repository ID | Fork | Verified parent/source | License | Attribution / handling |
|---:|---|---|---|---|
| 1473772296 | [ARTEX](https://github.com/TRTT-VOYAGE/ARTEX) | [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX), ID 1410961834 | AGPL-3.0 | Fork metadata parent and source agree. README retains upstream BaaRai links/badges; LICENSE carries the AGPL-3.0 text. **Preserve upstream copyright, AGPL terms, and source history. No MIT replacement or owner-credit insertion.** |
| 1473783332 | [Claude-BugHunter](https://github.com/TRTT-VOYAGE/Claude-BugHunter) | [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter), ID 1229774092 | MIT | README explicitly credits Sachin Sharma; LICENSE copyright is Sachin Sharma. **Preserve original author credit and MIT notice. Any separate Abu Taher contribution credit must be factual, scoped, and reviewed; none is added in this pilot.** |
| 1473784251 | [superpowers](https://github.com/TRTT-VOYAGE/superpowers) | [obra/superpowers](https://github.com/obra/superpowers), ID 1073224795 | MIT | README retains upstream project identity; LICENSE copyright is Jesse Vincent. **Preserve original copyright/license notice and upstream history. No replacement or attribution rewrite.** |

Observed fork default-branch HEADs:
- ARTEX: `4851aeea5a026810fc17bc5b49c7aaa5d73858cb`
- Claude-BugHunter: `c5ff11779ee00beda2cbe05d5093fcd4ecba8f04`
- superpowers: `22f0b463e7a5e579904dd6211a520321035526f7`

## 4. Pilot decision ledger

- **PASS —** six sample repository IDs resolved and matched the canonical inventory records.
- **PASS —** three sampled roots report `fork=false`; three sampled forks report `fork=true`.
- **PASS —** all three fork samples expose parent and source metadata; original owner/source identities were recorded.
- **PASS —** sampled fork LICENSE contents agree with the reported AGPL-3.0 / MIT identifiers.
- **PASS —** no upstream copyright/license notice was changed.
- **SAFE HOLD —** two root samples have no declared SPDX license and no conventional root `LICENSE` file was found in the tested path. This is not proof that no license terms exist elsewhere.
- **SAFE HOLD —** root authorship/provenance of all files, assets, templates, dependencies, and datasets is not yet independently verified.
- **NOT TESTED —** full 263-fork parent/license audit; full 102-public-root provenance/license audit; all README attribution sections; alternate license filenames/locations; branch protection and per-repository exact write grants.
- **NOT AUTHORIZED —** bulk README/LICENSE edits, license replacement, upstream fork modification, repository settings changes, or any fleet-wide write.

## 5. T-28 next gate

1. Continue read-only metadata collection using immutable repository IDs and exact live default-branch SHAs.
2. Expand parent/source/license checks across the full public fork index; preserve every upstream license and history.
3. Review each root's actual file provenance and third-party material before proposing a license.
4. Keep unresolved records in **SAFE HOLD**.
5. Prepare a single-repository, exact-path pilot PR only after the Owner's per-repository scope grant and current base SHA are recorded.

**No repository outside this Discovery Hub evidence report was modified.**  
**No PR was merged.**  
**Evidence status: pilot findings verified at the observed SHAs; full fleet status remains NOT VERIFIED.**
