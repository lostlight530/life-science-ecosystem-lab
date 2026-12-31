# 2026 | 年度运行产物归集

**Origin:** October 16, 2026 · **Review boundary:** December 31, 2026, 13:12 Asia/Shanghai (partial day)

This is the 2026 year-end checkpoint, not an assertion that the calendar year has already ended. The original [December 28 archive](../README.md), its [manifest](../manifest.json), exact report bodies, and the [independent synthesis](../../artifact-research/README.md) remain fixed. This continuation adds only separately observed Run and Artifact identities and newly recovered, verified byte relationships. It does not relocate or rewrite the previous archive.

## Year-to-cutoff reconciliation / 年月日汇总

| Creation month (Asia/Shanghai) | Observed Run IDs | Success | Cancelled | Scheduled | Artifact IDs | ZIPs recovered |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-10 (from October 16) | 626 | 585 | 41 | 33 | 0 | 0 |
| 2026-11 | 440 | 430 | 10 | 69 | 62 | 60 |
| 2026-12 (partial December 31) | 649 | 646 | 3 | 66 | 1163 | 1158 |
| Total | 1715 | 1661 | 54 | 168 | 1225 | 1218 |

The [calendar](calendar.json) gives all 77 observation dates from October 16 through December 31, plus monthly rollups, separately in UTC and Asia/Shanghai. Runs are bucketed by provider Run creation time; Artifacts by provider Artifact creation time. October's zero archived Artifact IDs reflects bounded retention visibility, not zero historical production. Earlier historical reference-only identities, failed observations and corrections remain in their original records. The current success/cancelled counts describe the retained union of observed IDs, not an all-time failure-rate estimand.

## New evidence / 本轮补录

- The exact prior Run cutoff was 2026-12-28T08:51:28Z. The inclusive bounded query returned 87 distinct IDs, one already retained; 86 additional IDs extend the archive through 2026-12-31T05:04:28Z. The latest source baseline is [main e33ea599](https://github.com/lostlight530/life-science-ecosystem-lab/commit/e33ea599b0081aa58eef6fa1c70c57919f6e8919)
- Per-Run Artifact lists returned 180 metadata rows, two IDs already retained. All 178 additional ZIPs were downloaded, matched provider size and SHA-256, and expanded with CRC validation; the 3,178 additional member occurrences and 27 nested archives contain 70 newly distinct member sets and 44 newly distinct nonarchive payloads. Repeated byte objects link to the original archive where applicable
- [Continuation manifest](manifest.json) defines file identities and scope. The continuation retains 30 additional exact UTF-8 repository-owned public report bodies across the previously reviewed institutional, project file-contract and execution schemas (235,350 bytes); the other 14 new payload objects remain reference-only. The previously reviewed 276 original exact report bodies remain at their original paths. No raw ZIPs, copied logs or upstream source bodies are republished

## Closing boundary / 跨年边界

The December 31 Shanghai date already contains 27 observed Run IDs and 51 Artifact IDs in this capture, but no scheduled Run ID at the cutoff. Scheduled creation, actual execution timestamps, accepted native state and scientific validation are separate. Preserve later 2026 receipts here when genuinely observed; the [2027 entry](../2027/README.md) starts with actual new-year evidence, rather than replacing the prior year or resetting production state.

Reproduce the two-layer archive check with `python artifacts/verify.py` from the repository root.
