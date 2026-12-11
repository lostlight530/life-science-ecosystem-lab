# Provenance policy

## 中文专业内容对应 / Chinese technical counterpart

**本文件确切边界 / Actual subject:** 源码版本、真实执行、Receipt、外部 DOI 和 GitHub 接受的来源与时间独立，不能把索引卡视为实际 Scientific Run

**English owning title:** Provenance policy

**可核验证据 / Required evidence:** 单独固定执行者、准确源码版本、具体输入 bytes、来源授权、实际命令与返回数据，以及人工接受或拒绝的记录，缺失的外部来源和历史运行日志保持未知 / Preserve independent actor, revision, input, source eligibility, execution and human disposition identities, a documentation check never proves biological truth

| English source section / 原文章节 | 中文专业定位 / Chinese subject map |
| --- | --- |
| Snapshot versus execution identities | 该软件研究对象的实现机制与限制 |
| Cross-component evidence and authority boundaries | 该软件研究对象的实现机制与限制 |
| Cross-infrastructure metadata and identity reconciliation | 该软件研究对象的实现机制与限制 |

**三项正式资产与两项独立实验组件的权责分界 / Three established assets and two experimental components:** 原生 Knowledge Workflow 是唯一受门禁约束的 `data/` 接受路径；Evidence Tool、Bio Tool、实验性 Framework、Research Workflows 和 Agent 提案均不继承生产写入授权 / Only guarded native Knowledge acceptance may persist governed `data/`; neither peer assets, experimental components nor Agent proposals inherit that authority.


The [dated origin-to-October-30 reconstruction](REPOSITORY_HISTORY_AND_PROVENANCE.md) recorded 42 PR objects, 234 main-reachable commits and 531 currently visible Runs at **that original historical cutoff**, not at all future times. The [full-history classification](taxonomy/README.md) separately pins 250 main-reachable commits, 57 PR objects and 274 tracked files at source main 94f5f0875e7f590846781e5557912730bc482221; the [additive provenance index](provenance/README.md) retains a later 684-Run source cutoff. The separately dated JSON snapshots are **project-authored, non-production historical evidence**: they do not replace Git objects, accepted `data/`, external institution records, expired Actions artifacts, direct scientific observations or reviewer authority. The [open claim/falsifier register](CLAIM_VERIFICATION_GAPS.md) keeps unknown, negative and unmerged evidence independently visible.

A [later append-only reconciliation](provenance/RECONCILIATION_2026-10-30.md) records an observed difference between two dated Actions API snapshots, including disappeared historical failures and an independent [daily native quality ledger](provenance/NATIVE_DAILY_QUALITY_2026-10-30.md). The original census is deliberately not rewritten. Per-run absence from a later API response is not evidence of its deletion mechanism or actor, and no retired-run metadata can substitute for missing original Job logs.

Each product must preserve the source identity needed to reproduce its result

Minimum evidence includes the repository, immutable commit, source path, content digest, schema version, validation command, and final status

Mutable branches may be used for development but must not be recorded as frozen execution identities

## Snapshot versus execution identities

The evidence candidate `run_id` is a **content-derived snapshot identifier** (prefixes of input and topic-profile digests), not a unique execution ID. Accepted receipts include `snapshot_id` and `execution_id`, and are written under `data/receipts/<execution_id>.json`. A historical snapshot may recur as A → B → A without overwriting its earlier receipt. Production supplies `gh-<GITHUB_RUN_ID>-<GITHUB_RUN_ATTEMPT>` explicitly; the local CLI allows `ls-knowledge lifecycle apply --execution-id <id>` or supplies a local UUID when unspecified. The accepted event ledger uses the execution identity as its unique `run_id` and records the snapshot identity separately. Legacy event entries remain verifiable.

Accepted `change_kind` distinguishes `INITIAL_SNAPSHOT`, `TOPIC_PROFILE_CHANGE`, `DOCUMENT_CONTENT_OR_SELECTION_CHANGE`, and `DOCUMENT_TEXT_UNCHANGED`. The last label means the selected source ID/repository/path/content-SHA256 tuples are unchanged even if Git revision or other provenance metadata has changed. **It does not claim that scientific meaning or source quality was verified**.

External states use explicit terms: `not-connected`, `prepared`, `submitted`, `accepted`, and `verified`

Authentication success, linked accounts, local metadata, or a passing unit test must not be represented as registry acceptance, institutional affiliation, scientific validity, or authorization for sensitive data


## Cross-component evidence and authority boundaries

**Current-source scope (2026-12-05):** [Research Workflows](../workflows/README.rst) has its own pinned implementation and report lineage; its results are experimental, not native acceptance, external registry verification or independent scientific truth. Frozen earlier counts and evidence surfaces remain unchanged.

An evidence identifier proves only the object and operation it names. Keep each independent product's evidence separate rather than converting a local success status into a cross-system certification.

| Producer or observer | Minimum independently inspectable object | What the object cannot attest |
| --- | --- | --- |
| Knowledge Workflow | Approved source/ref/path and content digest; candidate/snapshot identity; accepted Git commit, event and execution-specific receipt when persistence actually occurred | Scientific semantics of a matched passage, independent replication, or a new finding after `NO_MEANINGFUL_DELTA` |
| Evidence Tool | Versioned inspection/validation inputs and structured finding/report; upstream Git identity where collected | Execution of third-party scientific code, external standards certification or biological validity |
| Bio Tool | Input FASTA/PDB file bytes or fixed digest, parser invocation and bounded JSON composition/residue findings | Protein folding accuracy, input biological provenance, molecular geometry or clinical meaning |
| Experimental Framework | Versioned bundle and oracle, locally available byte hashes, declared method/lineage contract and `PASS`/`FAIL`/`INDETERMINATE` report | Actual method execution, nonlocal bytes, scientific result acceptance or a release covered by the frozen `v0.4.0` DOI |
| External Agent or maintainer observation | Dated original source, declared execution surface, fixed revision or artifact where available, review/decision record | Automatically verified Agent identity, acceptance of a proposal, account privileges or scientific truth |

For a cross-component research statement, reviewers should record which row produced each piece of evidence, the immutable revision or bytes actually checked, and the remaining gap between **observation**, **software validation**, **method suitability**, **independent scientific evaluation**, **human approval**, and **external registration**. These are different proof obligations, not a score to add together. The stable lifecycle is [DEFINE → PIN → QUALIFY → EXECUTE → EVALUATE → AUDIT → REVIEW → REPLAY](RESEARCH_METHODOLOGY.md). `PROPOSAL_ONLY`, `INDETERMINATE`, failures and negative findings must remain retrievable without being promoted to accepted `data/`.

The [FAIR4RS v1.0 Recommendation](https://doi.org/10.15497/RDA00068) motivates version-specific research-software identities; [W3C PROV-O](https://www.w3.org/TR/prov-o/) supplies a provenance vocabulary. The table above is a **project-owned review contract**, not a PROV-O serialization, FAIR4RS conformance certification or externally adopted standard.

## Cross-infrastructure metadata and identity reconciliation

Scientific software distribution and monitoring systems are different authorities. Each owns its own identifier, version semantics, update clock, permission model and evidence. An upstream catalog, downstream index, workflow registration, monitoring run, immutable software release and researcher's login must never be represented by a single unqualified status.

### Independent objects to preserve

| Object | Minimum observation | Boundary |
| --- | --- | --- |
| GitHub release | Tag, immutable commit, release time, software scope and artifact identity | A mutable main-branch ZIP is not a frozen version |
| Zenodo record | Concept versus version DOI, record/revision, downloadable archive and actual release relationship | Software archive is neither a peer-reviewed article nor a scientific result |
| WorkflowHub | Workflow ID **and version**, DOI, registered executable and source-version link | Portable CWL does not replace native GitHub Actions or prove biological validation |
| LifeMonitor | Workflow, suite, test instance, observation time, visibility and observed test status | Private dashboard, enrollment and one passing test do not prove public certification or durable uptime |
| bio.tools | Tool ID, captured source fields, version, reported update time, provenance of API result | Catalog inclusion or its own validation flags do not constitute scientific benchmarking |
| OpenEBench | Exact monitor URL, tool ID, response fields and source time, independently observed retrieval time | Active metadata monitoring is not a published scientific benchmark |
| LS Login or another identity provider | Authentication and authorization facts for an identified service at a dated observation | Identity linkage does not establish institutional affiliation or rights to publish |

Different platform IDs may describe related but **not identical** versioned objects. Record the exact relationship (catalogs, references, archives, tests or monitors) and evidence for that relation. Do not equate citation identifiers, Git SHA, WorkflowHub DOI and private monitoring UUID.

### Two-sided observation worksheet (not a new machine format)

For source-to-downstream metadata comparison, a reviewer should record:

- Upstream and downstream provider, canonical URL, object identifier and version (or **unknown**)
- Actual retrieval time in UTC **for each request separately**, transport result and permission scope
- Platform-reported update/time fields **verbatim**, with their stated or unknown semantics
- Original non-sensitive JSON response or byte digest and the exact observed field set
- Field mapping, transformation or filtering evidence, distinguishing missing, null, empty and unsupported fields
- Differences, conflicting observations, access failures, competing explanations and unresolved uncertainty
- Review decision: matching, differing, unmapped or inconclusive, with the next observation criterion

**Retrieval time, source update time, downstream embedded timestamp and archival creation time are different clocks.** A downstream value older than an upstream value supports a time-bounded discrepancy, not a conclusion that its importer is broken or that the upstream record vanished. Recheck raw fields before attributing drift to cache, batch cadence, mapping or permissions.

### Dated LS cross-platform case, not a live status claim

The repository's [machine-readable standards snapshot](../metadata/standards-status.json) contains a **2026-10-18 maintainer-observed** bio.tools record and OpenEBench metadata-monitoring record for the same tool ID. At that observation, OpenEBench carried an older description and empty credits/publications/repositories fields while the upstream bio.tools record had been updated. This is a historical field-difference observation; its cause was not demonstrated.

The corresponding reference endpoints are [bio.tools API](https://bio.tools/api/tool/life-science-protein-file-audit) and [OpenEBench monitor API](https://openebench.bsc.es/monitor/tool/life-science-protein-file-audit). **Neither API supplied a directly verified October 29, 2026 response in this review.** No current synchronization result, importer schedule, curator acceptance or new benchmark is asserted. Failed access is not silently replaced by an old cache or search summary.

The [WorkflowHub workflow version 2](https://workflowhub.eu/workflows/2347?version=2), the repository [LifeMonitor configuration guide](https://lifemonitor.eu/lm_wft_best_practices_github_app) and the archived v0.4.0 software release are related but independently governed objects. The project-level lifemonitor.yaml may override account-wide settings for explicit fields; its presence is not test evidence or permission to alter global defaults. The later experimental Framework was not part of the frozen v0.4.0 release.

### Investigation without unauthorized mutation

1. Pin both object identities and retrieval times; collect lawful non-sensitive responses or their exact digests
2. Compare only documented comparable fields, retaining unknown and null separately
3. Review service-authored schema and importer documentation **before** asserting a cause
4. Keep contradictory reports, temporary HTTP failures and zero/absent distinctions, without inventing an outage or scientific finding
5. If necessary, request explanation from the platform owning the record, preserving the reply as correspondence rather than a completed data migration
6. Submit a reviewed project observation if reproducible; do not mutate the live registry or accepted data/ based only on an external difference

This policy uses the entity/activity/agent distinction described in [W3C PROV-O](https://www.w3.org/TR/prov-o/) and component/version provenance concerns emphasized by [FAIR4RS](https://doi.org/10.15497/RDA00068). It does not claim RDF serialization, standards certification or that external systems adopt LS-specific review vocabulary.

## Native and accepted-state increment — Shanghai December 7–8, 2026

**Review boundary:** source main [`47824991`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/47824991cc275f4b738640b316dc3814b978a513); Actions creation-time query `2026-12-06T16:00:00Z .. 2026-12-08T04:43:46Z` (December 7 full Shanghai calendar day and December 8 as of the cutoff). The API returned all 8 rows it reported for this query; this is a visible-record census for the window, not the count of all historical executions

| Shanghai day | Daily Self-check | Continuity | Knowledge | Bio QA |
| --- | --- | --- | --- | --- |
| 2026-12-07 | [47801005683](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47801005683), Attempt 1, scheduled, both Jobs successful, head `18fc2456` | [47857020933](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47857020933), Attempt 1, scheduled, verify Job successful, head `47824991` | [47834383333](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47834383333), Attempt 1, scheduled, validate and apply Jobs successful, head `18fc2456` | No Bio run returned; weekly Friday cadence |
| 2026-12-08, partial | No run returned by cutoff | No run returned by cutoff | No run returned; weekly Monday cadence | No run returned; weekly Friday cadence |

The December 7 scheduled creations were at 10:31:30, 15:40:50 and 13:47:19 UTC for Daily, Continuity and Knowledge respectively. Compared with the corresponding same-day nominal UTC schedule times (01:41, 04:17 and 03:23), those are offsets of +08:50:30, +11:23:50 and +10:24:19. They are offsets of visible creation times, not measurements of dispatch or queue delay. On December 8 both daily nominal times had passed by the cutoff; no visible row by that point is neither a failed run nor full-day absence

**Formal acceptance witness:** the native Knowledge run's [receipt at the accepted commit](https://github.com/lostlight530/life-science-ecosystem-lab/blob/47824991cc275f4b738640b316dc3814b978a513/data/receipts/gh-47834383333-1.json) reports `APPLIED` and binds its validated head to `18fc2456`. The main commit records the receipt alongside the `data/` update; the separate Continuity run checks the resulting head `47824991`. The receipt classifies this as `DOCUMENT_TEXT_UNCHANGED`: record the persisted state increment, not an increment in source document text or a scientific finding

The other five visible successes are push or pull-request checks. The [aggregate validate run](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47715897579) and [Evidence Tool run](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47715897472) belong to `18fc2456`, not `47824991`. This review checked remote commit, receipt and Job metadata; it did not download Artifacts, rerun asset tests or replay earlier source bytes

**中文对账：**12 月 7 日返回 8 条运行记录，其中 3 条为定时运行；核对了自检、Knowledge 接受回执及最新主分支的 Continuity 验证。12 月 8 日只覆盖到观测截止点，无返回不等于失败或全日未运行。正式状态确有增量，回执分类为文档正文未变，不能记成新增科研内容


## Independent accepted-byte and visible-history replay — 2026-12-08 UTC

**Boundary:** pinned main [7b411f2](https://github.com/lostlight530/life-science-ecosystem-lab/tree/7b411f29679ca49ae5be2c2a5ce0ce91ba99412a), after [PR #117](https://github.com/lostlight530/life-science-ecosystem-lab/pull/117). Separate retrospective verification, not a new native execution, research finding or accepted-state mutation. Independent local ZIP checks were completed by 2026-12-08T05:13:15Z. The prior section's original cutoff and non-download scope are unchanged.

**Visible full-history reconciliation:** independently enumerated 12 unfiltered Actions API pages (11 × 100 + 98), with stable reported total 1,198, 1,198 unique IDs (within-page uniqueness and nonoverlapping page ID ranges). Latest included creation 2026-12-08T04:55:10Z; earliest 2026-10-16T10:43:41Z. Exact ID membership against the [December 5 pinned 1,165-ID archive](provenance/2026-12-05-docs-evidence-visible-runs.json) (blob `08cc3b535c0d45d9a91bb1d94aa189fab03bf8cd`): all 1,165 prior IDs retained, 33 new visible rows, all successful attempt 1. Current visible outcomes: 1,147 success, 51 cancelled; no currently returned failure. The earlier documented missing failure IDs, expired/deleted/inaccessible records and historical logs are not erased, and their absence is not an uptime claim. 116 visible schedule-triggered rows, six additions to the prior 110; other new rows are CI, not new scientific experiments. Newly visible scheduled IDs: 47525179969, 47633305985, 47656297087, 47801005683, 47834383333, 47857020933. Newly visible non-scheduled IDs: 47515672158, 47515677125, 47515677127, 47515677130, 47515767455, 47515767464, 47515767518, 47516151916, 47516156254, 47516156307, 47516235113, 47516235140, 47628824059, 47628845220, 47628845240, 47628933611, 47628933620, 47715770512, 47715787458, 47715787461, 47715897472, 47715897579, 47988897591, 47988902289, 47988902328, 47990192129, 47990192229. This is a live API visible-population reconciliation, not a reconstruction of all historical run attempts or jobs.

**Actual ZIP replay:** downloaded the four public Artifact ZIPs from the three December 7 scheduled runs. Recomputed whole ZIP SHA-256 in independent Python and compared with GitHub Artifact metadata; all four CRC checks also passed. Retained hashes and IDs, not copied ZIP bytes or upstream texts.

| Artifact ID | Origin run | Bytes | Recomputed SHA-256 |
| --- | --- | ---: | --- |
| 16049364401 | [Daily Self-check](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47801005683) institutional-defaults | 908 | `829747cf2f004c71120e2e71b65e5eb92f4e65b5a0b2a8833122dc35c3f39ca4` |
| 16050812223 | same run, project-custom | 13320 | `9bcde1dcf3aac6c332737e5a4320a1df983db4a41984d6dc43b6c875794ef86a` |
| 16066506786 | [Knowledge](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47834383333) | 32972 | `5cc12f7e55f3992d0e08ab131a15d756bf6beb43c9f2d18d35818117b12e63ec` |
| 16076326483 | [Continuity](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47857020933) | 964 | `4950a735ecd08955edf778d1f4ee7422cad85de4979a909cb0e7b0c8bb160a44` |

Independent Python recomputed Git blob SHA-1 over the original Knowledge ZIP member bytes (Git blob header plus bytes). Each matched the connector-returned pinned Git data blob identity: candidate `d805afb18e10f39652a59e2dad1128c9de7727ae`, knowledge `d70d70fe52d1273e4825f810ff868cf516f9f2f4`, entities `c54e5323f29e0fef7851d02602f3cd75172cc985`, relations `d3c0b236a7e996794216e24d6dcd61f9b9761997`, graph manifest `c0669116fd8d1de77b921f5bc0ac6f88116ce7b2`. Recomputed all 15 selected-text SHA-256 values, the knowledge and quality-report digests, and both canonical graph-array digests (17 entities, 26 relations). Read back all 15 upstream commit:path objects across the four declared source repositories; connector-reported Git blob SHA matched the candidate for 15/15. This upstream identity check is not an independently recomputed origin-transport byte digest or scientific verification. In-memory controls: one-byte ZIP mutation changed all four ZIP digests; deleting one graph row changed each of two canonical array digests (6/6 detected). The graph digest applies to canonical JSON arrays, not raw JSONL bytes.

At the pinned main, read all nine accepted events and nine corresponding receipts (Oct 17 through Dec 7). All nine unique event IDs form the recorded previous-event pointer chain; receipt execution ID, logical date, snapshot ID, output/evidence digest, outcome and change kind agree for 9/9. This is a pointer/field join, not an independent recomputation of every historical event digest. The latest accepted receipt remains APPLIED / DOCUMENT_TEXT_UNCHANGED.

**Quality and temporal control:** Knowledge and Continuity quality-report member bytes are identical; the earlier Daily Self-check quality report is different. Do not collapse these temporally distinct reports into a single simultaneous measurement. Knowledge Quality reports PASS with NO_HUMAN_LABELS, 26 fragments, three topics and nine review candidates; the earlier custom run reports PASS, 11 selected checks and zero blocking/advisory failures, but its embedded ecosystem preflight reports REVIEW_REQUIRED / MAIN_WORKFLOW_PORTABILITY_NOT_VERIFIED. The institutional report contains six public probes; neither account authority, registry admission, actual service health nor scientific validity is established. No frozen archive or external registry changed.

**Disposition:** independent bounded artifact/source-identity and visible Run-ID replay PASS; full historical job/attempt/artifact census and full independent local asset execution PARTIAL/BLOCKED. Local Git transport could not resolve github.com; no claim of rerunning every package test. Existing five-component and production-write contracts unchanged. New PR validation remains an engineering gate, not a new accepted knowledge event.

## December 8 Shanghai close — scheduled self-check and continuity

The two daily runs arrived after the earlier partial review. Both use [`d8bfa806`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/d8bfa8063df43ea7a82bcf8dad57f7b483f96140), attempt 1, and completed successfully. The observation window closes at December 9 00:00 Asia/Shanghai (December 8 16:00 UTC)

| Scheduled workflow | UTC creation / Shanghai | Jobs | Retained artifact IDs |
| --- | --- | --- | --- |
| [Daily Self-check](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48058892773) | 12:22:00 / 20:22:00 | Institutional defaults `147451491614`; project custom `147451491077` | `16166573717`, `16166602070` |
| [Accepted knowledge continuity](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48096320506) | 15:39:54 / 23:39:54 | Verify `147583310756`, accepted-state check and bounded Knowledge Quality audit | `16182774319` |

Creation offsets from the UTC cron expressions were +10:41:00 and +11:22:54 respectively, not measured scheduler latency. The bounded Actions query after the prior 04:55:10 UTC visible-history cutoff returned seven new IDs: the two scheduled rows above and five push or pull-request checks. No Knowledge or Bio QA scheduled run was returned for the December 8 Shanghai window; Tuesday is not their Monday or Friday cadence respectively. The separate [portable source/package replay](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47993055139) is a CI run, not an accepted knowledge event

The upload-job SHA-256 values match GitHub's artifact listing for all three IDs. This is a same-provider metadata cross-check, not independent ZIP verification: the continuity ZIP API returned HTTP 401 and the three public artifact links returned HTTP 404. Neither response establishes deletion or absence

The data tree at this head (faaabe9b0729bc51911c6e261c10364b7037a254) is byte-identical to the previously accepted 47824991 tree; the [last acceptance receipt](https://github.com/lostlight530/life-science-ecosystem-lab/blob/47824991cc275f4b738640b316dc3814b978a513/data/receipts/gh-47834383333-1.json) remains APPLIED / DOCUMENT_TEXT_UNCHANGED. Independent local replay matched the [Continuity job](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48096320506/job/147583310756) graph-verifier output: nine accepted events, 17 entities, 26 relations, and identical knowledge and graph digests. A separately regenerated quality report passed with 26 fragments, three topics, nine review candidates and NO_HUMAN_LABELS. It is a local replay, not the runner's downloaded artifact or a measurement of scientific precision or recall

Independent local checks on the pinned Git tree: 353 root, 39 Framework and 5 Research Workflows tests passed. The committed-state world-line checker, RO-Crate structural preflight, metadata and publication-boundary checks also passed. This does not establish any new production acceptance, external certification or scientific validation

**中文对账：**上海时间 12 月 8 日晚补齐了自检和连续性两条定时运行证据，晚到不等于此前的观测有误。独立核验覆盖 Git 状态与本地测试；三份证据包核到了上传日志和登记中的相同摘要，但未取得 ZIP 原件；本地复算与连续性日志一致，也没有把连续性检查记成新增科研成果

## December 9 UTC — bounded Daily observation and independent event-chain check

**PIN:** remote main [f8133225c9c90861d026af43e78906332b694016](https://github.com/lostlight530/life-science-ecosystem-lab/commit/f8133225c9c90861d026af43e78906332b694016), committed 2026-12-09T12:54:09Z. Latest scheduled Run included in this bounded query was created 2026-12-09T13:38:58Z (21:38:58 Asia/Shanghai); the Shanghai day is not closed. The Actions query reported 1,214 visible Run objects and the schedule-filtered query reported 119; only the recent 30 and 20 rows respectively were retrieved in this pass, not a full population enumeration or all-attempt census.

**EXECUTE / AUDIT:** [Daily Self-check 48314632773](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48314632773), attempt 1, exact pinned main, two successful Jobs and 16 successful Steps. The creation offset from the same-date 01:41 UTC cron is +11h57m58s, not measured scheduler latency. The project-custom log records all eleven check exits as PASS, including the advisory preflight process; its embedded semantic verdict was not read from the ZIP. Institutional log records PUBLIC_HTTP_READ_ONLY, not institutional approval or service health.

| Artifact | Provider-listed and upload-log SHA-256 |
| --- | --- |
| project-custom 16289208369 | 5b48416070c8e793321141e45bdd2172234615b30d9267be8e4a7de62f56e39b |
| institutional-defaults 16290779075 | be097b71b75674163bcbeef9ff30e8e8534e5e40047269751dd761b201934ade |

Both are unexpired in the API observation. ZIP bytes were not recovered in this pass; this is same-provider metadata agreement. December 9 Continuity was NOT_OBSERVED_AT_CUTOFF in the retrieved schedule rows; do not infer missed execution or scheduler cause. Latest observed scheduled Bio QA [47346237321](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47346237321) (December 4 13:41:28 UTC) has two successful Jobs, 18 Steps listed; not a new Bio experiment in this pass.

**REPLAY:** exact Git compare from [47824991](https://github.com/lostlight530/life-science-ecosystem-lab/commit/47824991cc275f4b738640b316dc3814b978a513) to the pinned main returns five commits and one changed path, this document only. The latest accepted receipt remains gh-47834383333-1, APPLIED / DOCUMENT_TEXT_UNCHANGED. Independently read nine events and nine receipts at the pinned main; all nine execution ID, date, snapshot, evidence/output digest, outcome and change-kind joins and predecessor pointers agree. A separate JavaScript SHA-256 implementation (standard abc vector checked) recomputed 9/9 canonical ASCII event digests; changing each event outcome invalidated 9/9 original hashes. This verifies recorded event identity, not full candidate/source/graph reconstruction, biological truth or new acceptance.

**REVIEW:** branch metadata protected=false, visible repository rulesets [], detailed protection GET 403; no administrative changes or bypass claim. Local Git transport failed DNS resolution, so full independent source-suite execution and historical runner/Artifact recovery remain PARTIAL/BLOCKED. Frozen negative evidence remains in the historical ledger. No changes to accepted data, release identities, registry policy, schedules or component implementations are justified by this bounded observation.

## December 10 UTC — bounded origin-to-current census, native Artifact recovery and template maintenance

**DEFINE / PIN / QUALIFY:** December 10 review at pinned [main b731022d](https://github.com/lostlight530/life-science-ecosystem-lab/commit/b731022d7280e22fe0fc9614467efc94ff53acfd), tree `c7266217e0255ba8278919bacb0157da7c7b63d7`; evidence read and local replay completed by 2026-12-10T02:33:07Z (10:33:07 Asia/Shanghai). Latest retrieved scheduled creation was December 9 18:00:03 UTC. No claim of a closed December 10 calendar day. The frozen historical registers remain intact; no new census file or acceptance event.

**EXECUTE / EVALUATE:** Enumerated 383 unique main-reachable Git commits through the root `00009a38bc136a7c245270770b005e4e102a870d` (2026-10-16), no missing parent in the returned set; 120 visible PRs (116 merged, four closed without merge, zero open), three GitHub Releases (v0.4.0, v0.5.0, v0.5.1). Complete returned recursive tree: 410 tracked blobs, 104 Markdown paths exactly matching the 104 registered paths, no tracked scratch/cache/backup/log filename candidate in the bounded scan. Relative to accepted commit [47824991](https://github.com/lostlight530/life-science-ecosystem-lab/commit/47824991cc275f4b738640b316dc3814b978a513), no paths added or removed; only AGENTS, MAINTENANCE, PROVENANCE and provenance INDEX changed. All accepted data path/blob identities remain equal. Current visible Actions census: 13 pages (12 × 100 + 20), 1,220 unique Runs (1,169 success, 51 cancelled; 617 push, 479 pull_request, 120 schedule, four workflow_dispatch); returned latest attempt is 1 for each. Scheduled Runs: Daily 52, Continuity 53, Knowledge 8, Bio 7, all currently visible parents successful. These are visible objects, not every historical attempt, a deletion ledger or a scheduler-reliability denominator. Prior missing historical failure/Artifact evidence remains unknown.

The previous December 9 observation is superseded only in its visibility cutoff: [Continuity 48368467605](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48368467605), attempt 1, exact b731022d, Job 148533822192, nine successful Steps, created 18:00:03 UTC (Dec 10 02:00:03 Shanghai), +13h43m03s relative to same-date nominal 04:17 UTC cron. [Daily 48314632773](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48314632773) remains two successful Jobs / 16 Steps; Dec 7 Knowledge [47834383333](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47834383333), attempt 1, two successful Jobs, 31 successful / one skipped Step, native post-push world-line 47824991. December 10 Daily not observed in the retrieved census; Continuity nominal time not yet due at the cutoff. No external dispatch. Bio latest previously observed Dec 4 Run 47346237321, not re-executed here. Schedule offsets are creation-time comparisons, not queue latency.

**AUDIT — independently recovered bytes:** Five outer ZIPs downloaded and SHA-256 verified against GitHub metadata, CRC clean (26 total outer members); nested portable crate CRC clean, 74 members, SHA-256 `9a918ff51e97d9fd87fb988be76b081a747f3795872472a59b0a75514a1460a7`.

| Artifact ID | Recomputed SHA-256 |
| --- | --- |
| 16317030442 Continuity | e308087fa6bc277426a303025845fa1194cfba9977ca04f62a9dd0322b47288a |
| 16289208369 project | 5b48416070c8e793321141e45bdd2172234615b30d9267be8e4a7de62f56e39b |
| 16290779075 institutional | be097b71b75674163bcbeef9ff30e8e8534e5e40047269751dd761b201934ade |
| 16066506786 native | 5cc12f7e55f3992d0e08ab131a15d756bf6beb43c9f2d18d35818117b12e63ec |
| 16300279958 portable | 2a51920ffee1e22497f614ab3469b4e4c9fb165ba38b6fd3d17cac246649779c |

Project execution receipt 48314632773-1 binds f8133225: 11/11 exits zero (10 blocking, one advisory), 3,221 ms reported; 63 manifest checks, zero errors; documentation 104 scanned, zero issues. The recovered ecosystem report actually states REVIEW_REQUIRED, not external acceptance. Institutional report at 13:39:12 UTC has six public observations: LS Login 301, WorkflowHub/FAIRDOMHub 200, LifeMonitor/OpenEBench/bio.tools 206, zero inconclusive. These are dated probe responses, not current provider certification. Project and Continuity knowledge-quality JSON are byte-identical: 26 fragments, three topics, nine review candidates, NO_HUMAN_LABELS, precision/recall null. The provider log's graph verifier records nine accepted events, 17 entities, 26 relations. No new scientific interpretation or registry change.

**REPLAY:** Independent local Python execution from recovered portable source: 39 Python paths, computed Git Blob hashes and sorted path/blob fingerprint match current remote tree (FNV-1a comparison fingerprint 8c5251c9; not a cryptographic aggregate seal). Nine positive subprocesses (Evidence validate; Knowledge build/verify; Graph project/verify; two Knowledge quality modes; Bio FASTA/PDB) exited zero, seven corresponding outputs byte-identical to native/Continuity/portable references. Three negative subprocesses (mutated candidate digest, invalid FASTA AC*, blank graph JSONL row) each exited 2. FASTA nominal report is WARN_UNCERTAIN_RESIDUES, not biological PASS. All five candidate/knowledge/graph Artifact member Git Blob identities independently match current main. Nine current events join all nine Receipts by execution/snapshot/date/outcome/change-kind/evidence-output digest; nine predecessor pointers match; eight archived candidates retained. This round checks the recorded chain, not a fresh all-candidate cryptographic replay. The previous Dec 8 full local replay remains dated evidence, not new Framework/Research Workflows execution. Direct local Git transport failed DNS; standalone CWL, full root/Framework/Workflows test suite, all historical attempts/Artifact bytes and independent current external registry or official-specification census remain NOT_EXECUTED/PARTIAL in this round. Hosted CI and its individual domains must be assessed separately.

**REVIEW:** main branch metadata protected=false and visible rulesets []; no server-enforced protection inferred or admin mutation. Existing template and documentation governance improvements only, no accepted data, registries, schedules, executable assets, metadata/release identities or frozen evidence changed. Actual required CI and merged-main verification belong to the publishing PR. Disposition: `VISIBLE_HISTORY_ENUMERATED / NATIVE_ARTIFACT_BYTES_VERIFIED / THREE_ESTABLISHED_ASSETS_BOUNDED_LOCAL_REPLAY_PASS / EXPERIMENTAL_FULL_LOCAL_REPLAY_NOT_EXECUTED / NO_NEW_SCIENTIFIC_CLAIM`.

**Independent corroboration during concurrent maintenance — 2026-12-10 UTC:** A separate bounded replay from the same pinned source recovered the five ZIPs above and additionally Evidence Tool Artifact `16300319963` from main-push Run [48335483842](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48335483842). Its actual ZIP SHA-256 `31c9ec9693d2ad0cbcd1fc50d4538dd34a71828aa23a3e6f5610a35d7f3f26d6` matched provider metadata; CRC clean. Its structural quality report has the same knowledge/report digests as Continuity (26 fragments, three topics, NO_HUMAN_LABELS); ecosystem report remains REVIEW_REQUIRED. The Tool candidate has distinct snapshot `bea144969f05ea5d-787471b78dfe37c2`, not a production receipt. Independently compared all 39 sorted Python path/blob identities individually, reran nine positive CLI controls and three negative controls, including a changed Graph entity ID (exit 2); these corroborate rather than multiply the earlier run populations. The local candidate-relative quality output adds source_binding (26 checked fragments, PASS, upstream authenticity NOT_ATTESTED, scientific truth NOT_EVALUATED) and therefore differs from the structural-only report by that field and the digest. No new production acceptance, full historical replay or experimental local-suite claim. Concurrent [PR #121](https://github.com/lostlight530/life-science-ecosystem-lab/pull/121) already maintains the open-research templates; retain its existing census and governance text instead of replacing it with a duplicate review.

**Independent follow-through at the same b731022d source cutoff (separate review, December 10 Shanghai):** Exact set join of the 13 returned pages against the frozen [December 5 1,165-ID population](provenance/2026-12-05-docs-evidence-visible-runs.json) retains every prior ID and adds 55 unique successful parents. The eight archived October failures and four #112 failures previously attributed to maintainer cleanup are still absent from this returned population; do not rewrite the original witnesses. All 73 commit parent/tree identities in the [December 5 source-history delta](provenance/2026-12-05-docs-evidence-source-history.json) match the current 383-commit traversal. The following exact incremental IDs reconstruct the 1,220-ID census from that frozen base without duplicating the archived population:

```text
47515672158 47515677125 47515677127 47515677130 47515767455 47515767464 47515767518 47516151916 47516156254 47516156307
47516235113 47516235140 47525179969 47628824059 47628845220 47628845240 47628933611 47628933620 47633305985 47656297087
47715770512 47715787458 47715787461 47715897472 47715897579 47801005683 47834383333 47857020933 47988897591 47988902289
47988902328 47990192129 47990192229 47992900374 47992909672 47992909716 47993055105 47993055139 48058892773 48096320506
48186488452 48186497975 48186498034 48187928956 48187936422 48187936516 48306473862 48306474347 48314632773 48335083283
48335151747 48335152657 48335483842 48335483856 48368467605
```

Ten scheduled rows after the December 5 cutoff were independently inspected at latest attempt 1: continuity 47525179969; daily/continuity 47633305985/47656297087, 47801005683/47857020933, 48058892773/48096320506 and 48314632773/48368467605; Knowledge 47834383333. All 15 Jobs succeeded, 14 visible non-expired Artifacts listed; the Knowledge failure-only diagnostics Step was skipped. The other 45 added parents were not schedule-triggered. Artifact listings and selected logs were re-read, not additional ZIP downloads; the original independent ZIP witness above remains distinct. The observation clock was 2026-12-10T02:32:50Z, not per-request timestamps.

A separate connector-side JavaScript SHA-256 implementation checked the standard abc known-answer vector, recomputed all nine canonical event digests and both canonical graph-array digests from the pinned JSON/JSONL records (9/9 and 2/2 matched). Outcome mutations changed all nine event digests; deleting one row from either graph array changed both digests. Independent six-field event/receipt joins (9/9), predecessor pointer check and graph row counts (17/26) also matched; mutated predecessor, receipt outcome and missing entity-row predicates rejected their controls. These are bounded independent data-identity checks, not execution of the repository's Python validators, an additional ZIP recovery or verification of scientific truth. Local Git DNS failed; external WorkflowHub and DOI web reads were unavailable, bio.tools/OpenEBench search did not yield exact object evidence, private LifeMonitor not reverified. No change to accepted data or historical witnesses.

## December 11 · late native evidence, visible-history delta and bounded independent review

**DEFINE / PIN / QUALIFY:** This review records the December 10 Daily/Continuity observations that were not yet visible at the previous cutoff. It does not reopen the frozen census or claim a new biological result. Initial main `0f657ce38aec3227879737a4e4d79041b59678cc`; during review [PR #128](https://github.com/lostlight530/life-science-ecosystem-lab/pull/128) merged independently to `fc867994e917bfff177e1e4d66d82b111b8a2be0`. The exact comparison reports only six added README lines; accepted data, executable contracts and this ledger are unchanged. Previous baseline `b731022d7280e22fe0fc9614467efc94ff53acfd` to initial main is 14 commits ahead, zero behind, with 28 changed paths in templates, documentation and the documentation profile; no accepted data or executable asset changes. Collection window: 2026-12-11 UTC; individual request timestamps were not retained. Distinguish provider creation timestamps from acquisition time.

**EXECUTE / EVALUATE — live Run census:** First full enumeration returned 13 pages (12 × 100 + 68), 1,268 distinct Run IDs, zero duplicates, 1,216 successful and 52 cancelled parents; 641 push, 501 pull_request, 122 schedule and four workflow_dispatch. All returned latest attempts were 1. Of the 122 currently visible scheduled parents, 53 Daily, 54 Continuity, eight Knowledge and seven Bio were successful. This is not the all-attempt or nominal-schedule population. A later exact set join reconstructed the 1,220-ID prior population from the frozen [December 5 index](provenance/2026-12-05-docs-evidence-visible-runs.json) (1,165 IDs) and the previous 55-ID increment above. The later enumeration retained every prior ID and added 50 unique IDs (1,270 visible total); the first 48 additions were 47 successful and one cancelled, and the final two were concurrent main-push Runs subsequently observed successful. The 12 previously archived failure IDs remain absent from the current population. Maintainer-reported cleanup attribution is retained with its existing scope; no per-object deletion, scheduler cause or historical success rate is inferred.

```text
48457721648 48457753624 48457774909 48457774944 48457846666 48457846752 48457880565 48457889864 48457889953 48457997052
48457997063 48458213984 48458220275 48458220279 48458265931 48458270497 48458270569 48458347161 48458347184 48458424975
48458431741 48458431745 48458525790 48458525821 48459881477 48459917362 48459917472 48460027611 48460027689 48461711998
48461717735 48461717757 48461835113 48461835175 48463476987 48463548059 48474965464 48502770651 48505068666 48505073166
48505073559 48505551158 48505551179 48586853960 48633061736 48723696464 48723700098 48723700268 48737892329 48737892382
```

| Native Run (attempt 1, initial main) | Created UTC | Jobs / Steps | Creation offset vs same UTC-date nominal cron |
| --- | --- | --- | --- |
| [48586853960 Daily](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48586853960) | 2026-12-10 15:58:39 | 2 / 16 successful | +14h17m39s |
| [48633061736 Continuity](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48633061736) | 2026-12-10 19:51:21 | 1 / 9 successful | +15h34m21s |

Daily has distinct institutional and project Jobs; Continuity has accepted-state verification and bounded Knowledge audit Steps. These are hosted Step conclusions, not direct institutional certification or a fresh local run. Latest visible Knowledge remains Dec 7 `47834383333`, receipt APPLIED / DOCUMENT_TEXT_UNCHANGED; latest Bio remains Dec 4 `47346237321`. No external dispatch, new scientific data or production write.

**AUDIT — Artifact metadata versus bytes:** Three unexpired Artifact records were listed. At the initial metadata-only cutoff, digests below were provider metadata; the subsequent byte-recovery review below independently verifies them.

| Artifact ID | Name | Bytes | Provider SHA-256 |
| --- | --- | ---: | --- |
| 16425480918 | institutional-defaults | 908 | `78924b2d20a31f5c74106d31e2206b57f285285d0173c49c7254b2d52290a0ab` |
| 16424451414 | project-custom | 14009 | `7dd8240bcd2fb5a8b6beba2719dd699da597b53cd7cd08ee8bc58a6c02bf0887` |
| 16449317230 | accepted-knowledge-continuity | 964 | `b26486aabe9e45600bb4cacae1cea02d333c94b173bb653b01600dd83f4af365` |

**REPLAY — independent bounded data checks:** Connector-side JavaScript separately implemented canonical sorted-key UTF-8 JSON and SHA-256, verified both empty-string and abc known-answer vectors, recomputed 9/9 event body hashes and 2/2 graph array digests, checked nine unique event IDs and 9/9 predecessor links and six-field event/Receipt joins. Current candidate's 15/15 embedded normalized text digests match; its declared output digest joins current Knowledge and the final event, and Knowledge digest joins the graph manifest. Graph counts 17 entities and 26 relations. Nine event outcome mutations and nine Receipt outcome mutations fail the respective hash/join checks; removing one row from each graph array changes both digests. This is fresh execution of a separate bounded oracle over connector-returned records, not upstream downloads, independent ZIP recovery, execution of the original Python validators or scientific replication. No new accepted events; nine Receipts remain.

**REVIEW — three scopes and concurrent integration:** Source and contract review read all five component entrypoint guides, AGENTS, the eight-stage methodology, maintenance acceptance, architecture, verification and collaboration boundaries. Exact #128 head `454153337a61d194d61509820de414197b09175d` aggregate Run [48723700268](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48723700268) had five successful Jobs (four domains plus verdict), independent Evidence Run [48723700098](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48723700098) had one successful Job. Merged-main push Runs [48737892329](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48737892329) and [48737892382](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48737892382) both subsequently report success. Separate Bio/Framework/Research Workflows execution was not newly established by these documentation checks. Branch metadata protected=false, rulesets returned [], detailed protection endpoint 403; no protection or bypass authority inferred. Local `git ls-remote` failed DNS, so full independent local root/Framework/Research Workflows/CWL execution, all historical Job/Attempt/Artifact replay, initial ZIP recovery and current external-source scientific qualification were NOT_EXECUTED/PARTIAL at the initial cutoff; the later bounded recovery below supersedes only its stated scope. New review PR must retain Draft/review boundary until applicable independent checks are satisfied. No taxonomy change is supported by this bounded delta; existing December 10 lesson already covers concurrent maintenance and Run cleanup, so no duplicate lesson is added.

Disposition: `VISIBLE_HISTORY_DELTA_RECONCILED / NATIVE_LATE_RUN_METADATA_OBSERVED / BOUNDED_INDEPENDENT_DATA_REPLAY_PASS / FULL_INDEPENDENT_COMPONENT_EXECUTION_NOT_EXECUTED / NO_NEW_SCIENTIFIC_CLAIM`.

**Subsequent independent byte recovery and executable replay — December 11 UTC:** The initial metadata-only limit was resolved for four exact outer ZIPs via the GitHub Artifact download interface and a separate local Linux Python 3.13.5 process. All four actual SHA-256 digests equal the provider digests, all ZIP CRC checks passed; outer member counts 1 + 5 + 1 + 9 = 16. The three native digests and sizes are in the table above. Merged-main portable Artifact `16497227781` from Run 48737892382 has 108780 bytes, SHA-256 `9cd1e40605badba1871a457c91314b627450da8ed81a26016847a7cc9c137b65`. Nested portable crate has 74 members, CRC clean, 108937 bytes, SHA-256 `b9d8369246f5b88643cd0e132716163085b19d66d6f62643e088b290570f3c91`. No full source-tree reconstruction is implied by the portable subset.

- Independently inspected the recovered project execution report: 11/11 exit zero, 0 blocking and 0 advisory failures, 2883 ms reported elapsed, exact source 0f657ce38 and execution 48586853960-1. File-contract report has 63 checks, zero errors; docs audit scanned 117 documents, zero issues. Ecosystem report remains REVIEW_REQUIRED. Recovered institutional report at 15:58:53 UTC: LS Login 301, WorkflowHub/FAIRDOMHub 200, LifeMonitor/OpenEBench/bio.tools 206, zero inconclusive. These are native dated observations, not this review's independent live institutional probes.
- Project/Continuity quality JSON is byte-identical, report digest field `e5bdae49dea6b121f08dfdb68c4448bbeb5cd7775cbd47c0932aadc79af4f15f`, 26 fragments, three topics, nine review candidates, no human labels, precision/recall null. Do not promote structural quality to scientific truth.
- From the nested portable crate, independently recomputed all 39 Python Git Blob SHA-1 identities and compared each with the exact remote tree `f5bb8ff4249e2d0b859edf56ef51a576fd571218` at fc867994 (423 tracked blobs overall). Executed ten nominal CLI subprocesses against the repository's portable fixtures: Evidence aggregate/validate; Knowledge build/verify; Graph project/verify; candidate-bound and structural-only quality audits; Bio FASTA/PDB. All exit 0. Four fresh output byte comparisons against the hosted merged-main portable reports matched: candidate SHA-256 `f05284882ed24dfa20a63a85d0f6492e2719b2b0ccb1e2dcdbcafbdefcf16e6a`; knowledge `c763a79ec03b1b750c5c336cd12f80a1a716afe1043c4c66277a272610c694bf`; FASTA `ca1697502ec1c48afef0631e8cfbce0ab3ea3e221243284c368a9ffeb19e1692`; PDB `7b99771c0ca9fc359d69530b815a86311c9a8fb3ee8184efb9c118ed92867a13`. Fixture graph 6 entities/6 relations/0 events; this is not the accepted 17/26/9 production graph. Nominal FASTA verdict WARN_UNCERTAIN_RESIDUES, PDB PASS within its file-quality contract.
- Three separately executed negative subprocesses rejected a zeroed candidate output digest, FASTA `AC*` and a blank JSONL graph row (exit 2 each). These are bounded software counterexamples, not independent biological oracles.

Direct full Git source acquisition remained unavailable (DNS; pinned codeload archive also not obtained). Full root regression, standalone CWL runner, Framework and Research Workflows independent local suites, all historical Attempt/Artifact recovery and scientific method qualification remain PARTIAL/NOT_EXECUTED. The three established assets now have fresh bounded independent executable replay, but the complete five-component acceptance contract is not yet satisfied. No new scientific claim, new source admission or accepted production change. Preserve Draft until required review/acceptance is established.

## December 11 · post-#129 identity reconciliation and independent file-quality contrasts

**DEFINE / PIN / QUALIFY:** Separate review of merged main `8710c6946405cfeeb74bbbe55ca06660c18cfecc` (tree `e55cb51d69f3a4bf76a7bfc58bd4889cfa0c42b4`), after [PR #129](https://github.com/lostlight530/life-science-ecosystem-lab/pull/129). This is an append-only observation, not replacement of its prior cutoff or a new native production cycle. Question: does the visible Run population preserve every prior identity, and do file bytes, normalized sequence identity, composition and structural validity support distinct claims? Source scope: synthetic short FASTA strings and the repository portable PDB fixture; no upstream biological source qualification or sample authentication.

**EXECUTE / EVALUATE — exact Run identity delta:** 2026-12-11T08:41:38.646Z–08:41:46.232Z, 14 API pages (12 × 100 + 78 + 0) all report total_count 1,278. Reconstructed the previous 1,270 IDs from the frozen December 5 1,165-ID index and the 55/50 increments above. All retained, zero duplicate IDs, eight additions, all successful, latest attempt 1. Population: 1,226 success, 52 cancelled; 647 push, 505 pull_request, 122 schedule, four workflow_dispatch. A separate page enumeration ending 08:45:28.593Z also returns 1,278 unique IDs and none of the 12 archived failure IDs. Neither absence nor latest-attempt metadata establishes individual deletion or every historical attempt.

| Added Run | Event | Jobs / Steps (success) |
| --- | --- | --- |
| [48738190020](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48738190020) | push | 1 / 10 |
| [48738250257](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48738250257) | pull_request | 1 / 10 |
| [48738250275](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48738250275) | pull_request | 5 / 46 |
| [48738749305](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48738749305) | push | 1 / 10 |
| [48738757338](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48738757338) | pull_request | 1 / 10 |
| [48738757464](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48738757464) | pull_request | 5 / 46 |
| [48744020416](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48744020416) | push | 5 / 46 |
| [48744020419](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48744020419) | push | 1 / 10 |

20/20 Jobs and 188/188 Steps, from explicit attempt-1 Job endpoints (rechecked at 08:45:15.232Z); 17 non-expired Artifact metadata records, not 17 downloaded ZIPs. No new schedule parent, no new accepted state. Both exact #129 merged-main checks succeeded; aggregate includes four domains and final verdict, not five independent component executions.

**AUDIT / REPLAY — new actual byte recovery and independent process execution:** Downloaded outer Artifact 16499792855 from merged-main Run 48744020416, 108,780 bytes, independently computed SHA-256 `6d4e2ed16e5f9d767066aae3d9e301e81132e7d39a6bd5b2c4a6058948e4bf9e`; both outer and nested portable-one.crate.zip pass ZIP CRC. Linux isolated temporary directory, Python 3.13.5, no credentials, native data writes or network acquisition. Recomputed Git Blob SHA-1 for 39 Python sources and compared a sorted path TAB blob LF manifest against an independently computed SHA-256 over exact remote tree rows: both `0bb926900ce3732c2c23a4699b766c50c0269f044235b210b33a08f838d67af0`. All 39 source identities match. Using PYTHONPATH set to crate root and .github/runtime, six fresh subprocesses (evidence aggregate/validate, knowledge build/verify, Bio FASTA/PDB) exit 0; candidate, knowledge, FASTA and PDB output bytes match their four hosted portable outputs. The fixture FASTA warning remains; no biological inference.

**Independent bounded contrast case — composition, normalized sequence and raw bytes:** Run `python -m bio_tool protein-fasta --input INPUT --output OUTPUT` on these literal bytes (Python bytes notation). Independent oracle uses SHA-256 of input bytes, SHA-256 of expected normalized sequence, and explicit residue counts; all assertions passed.

| Input bytes | Expected / observed status | Independent comparison |
| --- | --- | --- |
| `b'>sample\nACDE\n'` | PASS | A,C,D,E each 1; normalized sequence ACDE |
| `b'>sample\nEDCA\n'` | PASS | identical composition; different sequence digest |
| `b'>sample\r\nac\r\nde\r\n'` | PASS | same normalized sequence digest as ACDE; different raw digest |
| `b'>sample\nACDX\n'` | WARN_UNCERTAIN_RESIDUES | uncertain position 4 |
| `b'>sample\nACD*\n'` | exit 2 | rejected; no output file |

For a sixth contrast, replace columns 31–38 (Python slice [30:38]) of the first CA ATOM row of the pinned portable example.pdb with formatted finite 999.000, preserving other fields, then write LF-terminated text and run the PDB CLI. Raw digest changes to `568bd4bf3eea8c5fb821cf48df666aa474ee52e523d3bb74912ebb4c2c73b44d`; chain summaries and PASS remain unchanged. This is a negative control against interpreting file-quality PASS as geometry validity, not a claimed geometry test. The five FASTA invocations and one PDB contrast are distinct from the six nominal replay subprocesses. These cases demonstrate the measurement boundary of the current implementation, not sequence accuracy, biological function, fold accuracy or general scientific validity. No new lesson file: the existing normalization and scientific-nonclaim lessons already cover the transferable mechanism.

**Second independent evidence path:** Connector-side JavaScript, SHA-256 abc known-answer check, sorted-key canonical JSON; all nine event hashes, predecessor links and six-field Receipt joins match, 17 entity/26 relation rows match both graph manifest digests; all nine altered event outcomes change hashes. No production write. Four Research Workflows fixed-reference source Blob IDs also match their current original source counterparts; identity is not new execution.

**Source and contract applicability:** Compared the last separate Framework push [47513830028](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47513830028) (94d5dc55), Research Workflows push [46839362423](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/46839362423) (65d78185), and Bio push [47515767464](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/47515767464) (7ab2b829) against pinned main. No changes in the corresponding component source, fixture, test or separate workflow paths in these comparisons. Framework Linux and Windows Jobs succeeded; Research Workflows Linux 3.11 and Windows 3.12 Jobs succeeded; Bio offline succeeded and conditional pinned-field Job was skipped. These are retained hosted checks of unchanged component paths, not fresh local experimental suites. Direct Git DNS still failed; full independent checkout, full historical Attempt/Artifact reconstruction, standalone local CWL and fresh local experimental package suites remain PARTIAL/NOT_EXECUTED. This documentation-only evidence addition does not change executable contracts or assert completion of those broader gates.

**REVIEW:** At 08:45:07.971Z, main unchanged, zero open PRs, branch metadata protected=false; ruleset list returned empty, detailed enforcement not established. Proposed change is confined to this existing provenance file. Exact-head applicable CI and remote acceptance must be checked separately; no scientific claim promotion, registry/source change, native dispatch, release or accepted data modification.
