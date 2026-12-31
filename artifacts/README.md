# Life Science Actions Artifact Archive | 运行产物历史归档

**Repository origin:** 2026-10-16 · **Observation cutoff:** 2026-12-28 (partial day, Asia/Shanghai)

A standalone historical evidence collection, separate from production `data/`, the active workflows and published software versions. [Original provenance](../docs/provenance/INDEX.md) and immutable accepted receipts remain authoritative for their own historical cuts.

## Navigation

- [2026 year-end continuation and calendar](2026/README.md): frozen December 28 evidence plus independently captured increments through the stated partial-day cutoff
- [2027 continuation entry](2027/README.md): active annual entry for actual dated records, no pre-created execution evidence

- [Manifest](manifest.json): source commit and tree, coverage, recovery status and exact file identities
- `catalog/run-history-*.jsonl`: visible parent Run identities, all events and conclusions
- `catalog/daily-continuity-*.jsonl`: institutional, project and continuity evidence
- `catalog/asset-verification-*.jsonl`: Knowledge, Evidence, Bio and experimental Framework evidence
- `catalog/ci-diagnostics-*.jsonl`: validation diagnostics
- `catalog/portable-packages-*.jsonl`: portable crate identity and unpacked member mapping
- `catalog/member-sets-*.jsonl`: original archive member paths, byte counts, CRC32 and SHA-256; repeated sets stored once
- `catalog/payload-identities-*.jsonl`: distinct content identities and publication status
- `catalog/historical-not-visible-*.jsonl`: previous explicit Git evidence refs, not newly recovered bytes
- `reports/report-bodies-*.jsonl`: reviewed bounded repository-owned structured reports, exact UTF-8 bytes represented as a JSON string with their digest

## Evidence boundaries

The collection covers the initial enumerated visible artifact population, not every artifact ever created. Provider digest and size were independently checked against recovered ZIP bytes; nested archive CRC and each member digest were checked before removing temporary ZIPs. The public archive contains no ZIP or raw diagnostic logs; copied upstream source text, portable source package duplicates and other unreviewed payload bodies remain reference-only, not silently deleted or recreated. A SHA-256 reference does not enable recovery of unavailable bytes. A member-set digest is computed over sorted-key compact UTF-8 JSON of the member array in original archive order.

完整历史索引与实际恢复分开，保留失败、取消、不可见和未获取状态，不将早期元数据代替原始字节，不将同源重复文件计为独立科学证据

原始科研材料、生产接受、调度合同与历史纠正记录不变；公开层只保留经筛选的结构化结果和全部实际可核验内容身份，不公开原始日志、重复科研软件源码或上游文本

`python artifacts/verify.py` validates the frozen archive and annual continuations offline using only the Python standard library; the 2027 navigation-only state is valid until a reviewed manifest and annual verifier are supplied together; it does not execute historical artifacts or certify scientific conclusions.
