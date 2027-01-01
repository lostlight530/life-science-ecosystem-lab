# 2027 | 新年度运行证据

The 2027 index is the active calendar entry from 2027-01-01 Asia/Shanghai. The original directory handoff was navigation-only; the dated initial evidence record below is now admitted under the existing contract.

Continue the existing repository-native cadence and stable evidence identities; assign new records by actual provider creation time, retaining UTC timestamps and the observation time. Late recoveries of 2026 identities belong to the 2026 continuation rather than new 2027 occurrences. Deduplicate stable Run and Artifact IDs against prior years; content identity is not execution identity.

## Continuation admission / 后续证据准入

An annual continuation may enter this directory only with its own `manifest.json` with `year: 2027`, `previous_year_manifest_sha256` binding the exact 2026 continuation manifest, exact file byte/row identities, and an annual `verify.py`. Only reviewed JSON or JSONL evidence may enter the manifest. Its verifier must reconcile provider creation year, Run/Artifact IDs and reference closure against both earlier catalogs; preserve unavailable/recovery states, exclude raw archives and check accepted report bodies separately. The root archive verifier checks exact inventory and byte identities before delegating to that reviewed annual verifier. An annual entry alone does not create an evidence identity or schedule.

跨年入口仅供导航；实际新增归档须同时具备年度清单及独立核验程序，绑定 2026 清单身份，去重既有 Run/Artifact 标识，核对源时间、字节及引用闭合；不预填执行数据

原生合同与生产数据继续沿用既有路径，不重置状态；跨年只切换历史记录年度入口，不创造新的运行、科研结果、发布或调度

[2026 evidence checkpoint](../2026/README.md) · [Original frozen archive](../README.md) · [Current documentation](../../docs/README.md)

## January 1 partial-day baseline / 元旦有界基线

The initial [manifest](manifest.json) binds the completed visible 2026 manifest and the exact inventory of this year's [calendar](calendar.json), [Run identities](runs-01.jsonl), [Artifact identities](artifacts-01.jsonl), [member sets](member-sets-01.jsonl) and [payload identities](payload-identities-01.jsonl). Seven actual PR/push maintenance CI Runs generated 19 visible Artifact identities; all 19 ZIPs independently matched provider byte sizes and SHA-256, and their members passed CRC validation. These yield 445 file occurrences, four nested archives, seven new member-set identities and one new reference-only payload; prior-year content identities are reused and no new exact report bodies are published.

The latest captured Run was created at 2026-12-31T17:04:25Z (01:04:25 Shanghai, January 1). The separate schedule-only provider query at 2027-01-01T05:13:29Z (13:13:29 Shanghai) returned zero visible Run identities after 00:00 Shanghai. The nominal 09:41 Daily, 10:19 Friday Bio and 12:17 Continuity windows had elapsed at this observation; they are recorded as NOT_OBSERVED_AT_CUTOFF, not failed, skipped or never executed. This is a partial-day view, not a complete day or newly accepted production state.

中文：仅归档七个已实际完成的维护 CI Run 与十九份实际恢复的 Artifact；原生定时任务暂未在本次查询出现，不能推断未执行；后续观测按原合同追加，不提前启动任务
