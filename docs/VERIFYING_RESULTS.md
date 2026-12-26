# Understanding verification results

## 中文专业内容对应 / Chinese technical counterpart

**本文件确切边界 / Actual subject:** PR CI、CLI 验证、Framework 合同检查、生产 Receipt 和外部科研结论属于不同证据表面

**English owning title:** Understanding verification results

**可核验证据 / Required evidence:** 单独固定执行者、准确源码版本、具体输入 bytes、来源授权、实际命令与返回数据，以及人工接受或拒绝的记录，缺失的外部来源和历史运行日志保持未知 / Preserve independent actor, revision, input, source eligibility, execution and human disposition identities, a documentation check never proves biological truth

| English source section / 原文章节 | 中文专业定位 / Chinese subject map |
| --- | --- |
| Seven independent evidence surfaces | 七类相互独立的证据 |
| Required pull-request verdict | 该软件研究对象的实现机制与限制 |
| Framework evidence levels and strict abstention | 该软件研究对象的实现机制与限制 |
| Tool report decisions | 该软件研究对象的实现机制与限制 |
| Graph claims and reproducibility | 该软件研究对象的实现机制与限制 |
| Native workflow reading guide | 该软件研究对象的实现机制与限制 |
| Cross-version knowledge review | 该软件研究对象的实现机制与限制 |
| Research claim decisions are not executable verdicts | 该软件研究对象的实现机制与限制 |

**三项正式资产与两项独立实验组件的权责分界 / Three established assets and two experimental components:** 原生 Knowledge Workflow 是唯一受门禁约束的 `data/` 接受路径；Evidence Tool、Bio Tool、实验性 Framework、Research Workflows 和 Agent 提案均不继承生产写入授权 / Only guarded native Knowledge acceptance may persist governed `data/`; neither peer assets, experimental components nor Agent proposals inherit that authority.


This project's established Workflow and two Tools, experimental Framework and experimental Research Workflows produce **bounded engineering evidence**, not clinical/biological correctness or external platform certification. Determine *exactly which artifact, version, command and check* supports a statement.

For an end-to-end **read-only replay with negative controls and claim-level review fields**, see [Cross-asset evidence replay](EVIDENCE_REPLAY_PROTOCOL.md). For cross-service identity, version and standards compatibility, see [Interoperability review](INTEROPERABILITY_REVIEW.md). These guides add no new executable guarantee.

## Seven independent evidence surfaces

| Evidence level | Observable result | Does **not** establish |
| --- | --- | --- |
| Local Tool inspection | JSON + optional Markdown and SARIF, PASS / WARN / FAIL | A scientific conclusion, remote website reachability, full standards conformance |
| Evidence collection/aggregation | Approved source revision, object identity, digests, diagnostics, candidate eligibility | The scientific meaning of the source documents is correct |
| Computational knowledge replay | Deterministic knowledge JSON, source-linked JSONL and FTS5 queries on a specific input | That the synthetic fixture is a live GitHub observation or causal inference |
| Bio Tool data audit | Protein FASTA composition or first-model PDB observed C-alpha inventory; Lipid FA/TG annotation counts, declared levels and method/input identity | Sequence correctness, folding accuracy, molecular geometry, biological interpretation or clinical suitability |
| Independent Framework assessment | Generic local-byte/lineage check, plus separately callable Protein and Lipid source/report identity, domain invariants and typed abstention | That method execution actually occurred, a biological sample was identified, or a scientific claim was accepted |
| Independent research workflow report | Pinned implementation/input identity, bounded computation, result digest and declared lineage | Independent method attestation, accepted state, biological truth or a complete Workflow Run RO-Crate |
| GitHub native durable lifecycle | Completed scheduled/authorized job **plus** accepted `data/` commit and state verification | That third-party registries accepted or independently reproduced the software |

The independent research workflow adds a separate evidence surface: fixed-input, fixed-reference Protein computation and declared lineage, or pinned-input/method Lipid local composition with separately recorded Tool and domain-contract outcome. `SUCCEEDED` for Lipid execution can coexist with a domain-contract `FAIL`; a domain PASS is not molecular identity. `COMPLETED` and software-contract `PASS` do not override input warnings or establish scientific validity. `NOT_REVIEWED`, `NOT_ASSESSED` and `NONE` preserve review, scientific and production authority boundaries. See [its component guide](../workflows/README.rst).

## Required pull-request verdict

The required validation workflow starts four independent domains on every pull request and `main` push: `Repository contracts`, `Knowledge Workflow`, `Evidence Tool` and `Portable package`. Their diagnostic artifacts use failure-safe upload steps, but the checks themselves are not allowed to continue on error. The aggregate `validate` check preserves the existing required-check name and succeeds only when all four domain results are `success`

A failed domain does not cancel or skip the other domains, so one run can expose multiple independent defects. A canceled workflow is not converted into a passing verdict. No contributor identity, GitHub App or Bot account receives a bypass. External service reachability and registry acceptance remain outside this required local verdict

Framework changes additionally run the independent `standalone-framework` Linux check and `windows-cross-platform` check. The Windows check is evidence that repository line-ending policy preserves exact fixture bytes and deterministic output; it does not expand the required aggregate verdict or claim scientific portability

The separate research-workflow CI checks the Protein reference workflow as a separately installed distribution and the Lipid composition across the three existing distributions, on Linux/Python 3.11 and Windows/Python 3.12. It is not part of the original aggregate `validate` verdict. Neither a successful aggregate nor independent CI alone proves server-enforced merge protection.

## Framework evidence levels and strict abstention

`ls-framework assess` defaults to exit 0 for `PASS` **or** `INDETERMINATE`; an abstention is not an affirmative verification. The optional `--require-pass` returns exit 2 for `INDETERMINATE` and 1 for `FAIL`, allowing downstream automation to refuse incomplete evidence. The JSON `status` and `not_verified` fields are authoritative within the narrow engineering contract, not scientific truth.

The general Framework assessment and synthetic challenge file-output entrypoints write via temporary sibling files and replace the destination only after the new report has been flushed. In an ordinary failed write or failed replacement, this avoids truncating an existing complete report; no claim is made about power-loss durability or concurrent writers. The output path still passes the existing refusal guard, and reports remain local engineering evidence rather than accepted production state.

The Framework metric `declared_cross_domain_steps` counts distinct-domain crossings across the **union of each step's input and output assets**, including a one-input transformation. It does not count verified executions: a failed or unknown declared step may still contribute to this descriptive metric, while the report retains an `INDETERMINATE` outcome and the relevant warning. For outcome interpretation, prefer `status`, `errors`, `warnings` and `not_verified` over a metric name alone.

Both `ls-framework assess` and `python -m ls_framework.challenge` use the shared report-path guard. It rejects destinations replacing the input bundle, lying inside the selected input evidence root, or targeting a discovered Git checkout's `data/` / `.git/`. Git roots are discovered from ancestors of the current working directory, input root, bundle and destination, including when launched from a checkout subdirectory. This is a refusal guard, **not** a general filesystem sandbox; other output paths and concurrent filesystem races remain outside its assurance. See [independent Framework assurance](../framework/docs/ASSURANCE.md).

The domain-specific `ls-framework assess-protein` and `assess-lipid` return separate stdout-only reports, with the same strict abstention exit policy under `--require-pass`. Protein checks source binding and report count/uncertainty invariants, not folding; Lipid checks source/report binding and annotation consistency, not molecular identification. The general RSE engine remains unchanged. See [domain guide](../lipid/README.rst).

## Tool report decisions

`ls-evidence inspect` returns **0** for PASS or WARN; **1** for FAIL; **2** for invalid usage or inspect errors. The static preflight now distinguishes root `CITATION.cff` from recognized alternative citation guides (`CITATIONS.md`, `CITATION.md`, `CITATION.txt`); finding a guide remains WARN rather than an unsupported CFF PASS. A service repository is not required to include a workflow's root RO-Crate metadata. Nested crates are not assessed by the root-level rule. Read the `status`, `findings`, `scope` and `unverified` keys in the JSON report instead of assuming exit code 0 means scientific verification. Do not report `WARN` as certified success.

`ls-evidence audit-docs` checks pinned **local Markdown links**. The listed external URLs are inventory records and are **not** confirmed reachable. It returns an error if a local link is missing, unsafe or unsupported.

## Graph claims and reproducibility

The current JSONL graph is a deterministic projection of the verified source-cited knowledge map. `SOURCE_MATCH` means a topic matched a source document; it does not prove an empirical relation. The SQLite FTS5 index is built in memory at query time and is not a second authoritative datastore.

```sh
ls-knowledge graph verify --dir build/graph --knowledge build/replay/knowledge.json
ls-knowledge graph search --dir build/graph --query workflow --limit 5 --hops 1
```

To reproduce the query, preserve the exact knowledge input and the `entities.jsonl`, `relations.jsonl` and `graph-manifest.json` outputs and record the repository commit. For accepted main-branch graph events, the append-only event-chain verification is included in state checks. Accepted receipts distinguish per-attempt `execution_id`, content-addressed `snapshot_id` and `change_kind`, so restoring an earlier source snapshot does not reuse an earlier event or receipt. `DOCUMENT_TEXT_UNCHANGED` is a selected-text comparison, not a proof of new scientific knowledge.

Prior-state validation happens **before** any accepted apply, including when the new evidence is unchanged. An invalid old ledger, current snapshot or latest receipt produces `EXISTING_STATE_INVALID_NO_APPLY`, not a new success or an implicit repair. Logical dates are validated as canonical calendar dates and snapshot IDs are bound to their input/profile digests.

An independently reconstructed [three-run native continuity field audit](NATIVE_CONTINUITY_FIELD_AUDIT.md) shows why two committed `DOCUMENT_TEXT_UNCHANGED` events are not equivalent to `NO_MEANINGFUL_DELTA`, and why a new upstream Git revision need not imply altered selected text or scientific novelty. The October 19 metadata-only acceptance's **implementation cause is established**: bootstrap `changes[]` reclassification changes the candidate output digest and hence the accepted Knowledge object, so the three-part `NO_MEANINGFUL_DELTA` guard fails. Whether this bookkeeping transition *should* count as a meaningful accepted event remains an explicit **policy question**, not a confirmed runtime defect. An isolated synthetic regression now characterizes both reclassification and stable-repeat behavior.

## Native workflow reading guide

1. Check the GitHub Actions event: PR/push CI, synthetic CWL replay, manual observation and scheduled persistence are different events
2. Inspect `build/workflow-profile.json`; confirm the profile ID, authority, source/topic paths and SHA-256 values. Only `native` is persistence-eligible
3. Confirm the expected source revision and GitHub run conclusion
4. Inspect `build/source-diagnostics.json`, `projection_eligible`, and machine-readable reports
5. For durable claims, verify an actual accepted `data/` commit, current knowledge and associated receipts; **no-change, failed or conflicted runs are not new knowledge production**. `ls-knowledge state verify --repository-root . --require-accepted` rejects an empty bootstrap tree, while the ordinary state command checks only any state currently present. The strict check also binds the latest accepted graph event to the active evidence candidate, so a valid but substituted candidate cannot pass as the accepted state.
6. Treat WorkflowHub, LifeMonitor and bio.tools as externally verified states only when a genuine registry or monitoring record exists

[Getting Started](GETTING_STARTED.md) · [Provenance](PROVENANCE.md) · [Maintenance](MAINTENANCE.md)

## Cross-version knowledge review

`ls-evidence audit-knowledge` performs an offline and bounded structural audit. Its digest and graph checks are not independent extraction verification: a newly recalculated digest can authenticate the bytes of a fabricated fragment without authenticating the external passage. Use `knowledge verify` with the fixed candidate and topic registry for source-text derivation, then separately review scientific relevance. The optional labeled set measures selection performance only on precisely those supplied cases; an unlabeled run returns null precision/recall. Source revision changes with unchanged selected text never imply scientific novelty. Malformed graph identities and non-integer or missing counters are structural failures, not valid source relations or numeric coercions; the audit writes a controlled FAIL report and skips candidate-relative binding when the current map fails this boundary.

A separate read-only `life-science-continuity.yml` schedule can observe accepted Git state without acquiring write permission. Its success proves a single check at the recorded Git revision, not multiple-week production durability. The original production lifecycle alone owns allowed `data/` writes.

## Research claim decisions are not executable verdicts

The [research claim review contract](RESEARCH_METHODOLOGY.md) distinguishes software correctness, evidence integrity, method suitability and scientific validity. Passing one does **not** imply the others.

| Evidence available | Defensible statement | Not supported by that evidence |
| --- | --- | --- |
| One CLI check and its regression tests pass | The named software behavior passed at the identified code/input revision | The method is suitable for every research question |
| Git object, digest and path match | The specified bytes and provenance are internally consistent | The source author's biological interpretation is true |
| A domain-specific controlled comparison succeeds | A bounded metric was observed against a named reference and protocol | Generalized accuracy or independent replication outside the sample |
| Two Agent narratives agree | Their written assertions agree within the stated window | Authenticated independent runtimes or scientific consensus |
| A workflow or software registry shows a version | A platform exposed that record at a dated observation | Peer review, scientific approval or authorization for sensitive data |
| Two catalog/monitor response fields differ | A dated comparison found a difference | Importer failure or loss of the upstream data |

For quantitative evidence retain numerator, denominator, unit, observation window, sampling criteria, nulls and missingness, uncertainty and excluded attempts. A reported zero is not interchangeable with missing or unavailable data. Preserve negative controls, abstentions and contradictory evidence.

Human-review prose such as **PROPOSED**, **ENGINEERING_VERIFIED**, **SCIENTIFICALLY_EVALUATED**, **REVISED**, **NO_FINDINGS** and **BLOCKED** does not add executable status values. Actual CLI, CI and native production outcomes remain defined by the existing machine reports and Git receipts. A PR merge accepts a code/document change, not automatically every scientific assertion in its discussion.

See [cross-infrastructure provenance reconciliation](PROVENANCE.md) for a two-clock upstream/downstream procedure. An inaccessible external API during a documentation review is an unresolved observation, not proof the service is offline.

## Candidate-relative independent binding (2026-11-25)

Use `ls-evidence audit-knowledge --knowledge data/knowledge/current.json --candidate data/inputs/current/candidate.json --topics evidence/profiles/topics.json --output build/source-bound-quality.json`. The Evidence Tool recomputes the selection set and checks source identity, alias matches and literal excerpt containment without importing the Knowledge builder. Structural-only PASS remains explicitly weaker. Candidate validation is shared: the envelope must be a JSON object, Git identities and SHA-256 digests must be hexadecimal strings (not JSON numbers), and raw byte sizes must be non-negative integers (not booleans). A recalculated digest does not waive these type or snapshot-identity requirements; candidate-relative checks do not attest remote source authenticity, exact passage selection policy, semantic relevance, independent human review or scientific truth. The new regression replays actual pinned SEEK `.ruby-version` values (3.3.10 → 3.3.14) in a temporary state root; it must record a content change and then no meaningful repeat delta, never a production acceptance. The source file is not in the approved production selection. No human labels are manufactured; integer labels are rejected.

## Dated domain-report falsifier · 2026-12-26

The independently checked Lipid literal projection rejects a report that
changes sum carbon count, replaces chains with a different composition of
the same total, or changes a declared double-bond geometry. These are
bounded annotation consistency violations even when the report contains
consistent arithmetic. They do not prove biological identity, method
suitability or a scientific hypothesis. See [correction history](PROVENANCE.md#december-26--domain-alignment-current-contract-audit).
