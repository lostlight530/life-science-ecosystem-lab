# 2027 | 新年度运行证据

The 2027 index is the active calendar entry from 2027-01-01 Asia/Shanghai. It is navigation only until independently observed identifiers and recovered evidence are recorded. No 2027 execution, Artifact recovery, accepted state or scientific finding is claimed by this handoff.

Continue the existing repository-native cadence and stable evidence identities; assign new records by actual provider creation time, retaining UTC timestamps and the observation time. Late recoveries of 2026 identities belong to the 2026 continuation rather than new 2027 occurrences. Deduplicate stable Run and Artifact IDs against prior years; content identity is not execution identity.

## Continuation admission / 后续证据准入

Keep this directory navigation-only until a reviewed annual continuation exists. The first actual 2027 evidence change must include its own `manifest.json` with `year: 2027`, `previous_year_manifest_sha256` binding the exact 2026 continuation manifest, exact file byte/row identities, and an annual `verify.py`. Only reviewed JSON or JSONL evidence may enter the manifest. Its verifier must reconcile provider creation year, Run/Artifact IDs and reference closure against both earlier catalogs; preserve unavailable/recovery states, exclude raw archives and check accepted report bodies separately. The root archive verifier checks exact inventory and byte identities before delegating to that reviewed annual verifier. An annual entry alone does not create an evidence identity or schedule.

跨年入口仅供导航；实际新增归档须同时具备年度清单及独立核验程序，绑定 2026 清单身份，去重既有 Run/Artifact 标识，核对源时间、字节及引用闭合；不预填执行数据

原生合同与生产数据继续沿用既有路径，不重置状态；跨年只切换历史记录年度入口，不创造新的运行、科研结果、发布或调度

[2026 evidence checkpoint](../2026/README.md) · [Original frozen archive](../README.md) · [Current documentation](../../docs/README.md)
