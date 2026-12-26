# Research lessons — thematic navigation

All dated lesson texts remain on their original paths. Categories index transferable methods, not biological results or counts of accepted research. Use each lesson's own pinned evidence and correction history. New lessons require material evidence; an unchanged review needs no new lesson.

## Evidence identity, retention and replay

- [2026-10-31-cloud-history-replay](2026-10-31-cloud-history-replay.md)
- [2026-10-31-periodic-evidence-closure](2026-10-31-periodic-evidence-closure.md)
- [2026-11-02-frozen-history-vs-live-state](2026-11-02-frozen-history-vs-live-state.md)
- [2026-11-05-historical-paths-and-byte-identity](2026-11-05-historical-paths-and-byte-identity.md)
- [2026-11-09-frozen-tests-vs-native-continuity](2026-11-09-frozen-tests-vs-native-continuity.md)
- [2026-11-17-frozen-history-vs-live-accepted-state](2026-11-17-frozen-history-vs-live-accepted-state.md)
- [2026-11-20-run-retention-and-denominator-drift](2026-11-20-run-retention-and-denominator-drift.md)
- [2026-11-27-artifact-digests-and-nested-verdicts](2026-11-27-artifact-digests-and-nested-verdicts.md)
- [2026-12-01-artifact-retention-and-calendar-closure](2026-12-01-artifact-retention-and-calendar-closure.md)
- [2026-12-03-envelope-payload-and-execution-identity](2026-12-03-envelope-payload-and-execution-identity.md)
- [2026-12-08-artifact-access-versus-existence](2026-12-08-artifact-access-versus-existence.md)

## Runtime clocks, gates and coverage

- [2026-10-30-evidence-census-and-runtime-quality](2026-10-30-evidence-census-and-runtime-quality.md)
- [2026-11-01-run-identity-and-clock-boundaries](2026-11-01-run-identity-and-clock-boundaries.md)
- [2026-11-02-job-gates-and-evidence-visibility](2026-11-02-job-gates-and-evidence-visibility.md)
- [2026-11-03-native-success-is-not-universal-execution](2026-11-03-native-success-is-not-universal-execution.md)
- [2026-11-04-cron-offset-observation-and-conditional-jobs](2026-11-04-cron-offset-observation-and-conditional-jobs.md)
- [2026-11-05-cron-jobs-evidence-boundaries](2026-11-05-cron-jobs-evidence-boundaries.md)
- [2026-11-23-schedule-time-observability](2026-11-23-schedule-time-observability.md)
- [2026-12-04-step-count-erratum-and-cross-platform-payloads](2026-12-04-step-count-erratum-and-cross-platform-payloads.md)
- [2026-12-07-creation-buckets-and-repeated-evidence-occurrences](2026-12-07-creation-buckets-and-repeated-evidence-occurrences.md)

## Acceptance, scientific nonclaims and authority

- [2026-10-31-observation-without-claim-promotion](2026-10-31-observation-without-claim-promotion.md)
- [2026-11-06-visible-history-and-scientific-nonclaims](2026-11-06-visible-history-and-scientific-nonclaims.md)
- [2026-11-07-closed-branch-is-not-main-acceptance](2026-11-07-closed-branch-is-not-main-acceptance.md)
- [2026-11-08-green-checks-are-not-scientific-acceptance](2026-11-08-green-checks-are-not-scientific-acceptance.md)
- [2026-11-24-acceptance-is-not-discovery](2026-11-24-acceptance-is-not-discovery.md)
- [2026-11-26-candidate-relative-binding-and-method-transfer](2026-11-26-candidate-relative-binding-and-method-transfer.md)
- [2026-12-02-typed-live-namespace-and-frozen-history](2026-12-02-typed-live-namespace-and-frozen-history.md)
- [2026-12-06-independent-execution-scope-and-reference-labels](2026-12-06-independent-execution-scope-and-reference-labels.md)
- [2026-12-10-maintainer-run-cleanup-and-concurrent-review](2026-12-10-maintainer-run-cleanup-and-concurrent-review.md)

- [2026-12-15-upstream-content-and-knowledge-propagation](2026-12-15-upstream-content-and-knowledge-propagation.md)

## Failure analysis and reusable repair methods

- [2026-10-30-error-detection-and-audit](2026-10-30-error-detection-and-audit.md)
- [2026-11-10-repair-success-does-not-erase-failed-gates](2026-11-10-repair-success-does-not-erase-failed-gates.md)
- [2026-11-13-fail-closed-paths-and-cancelled-jobs](2026-11-13-fail-closed-paths-and-cancelled-jobs.md)
- [2026-11-15-generalizable-research-software-failure-catalog](2026-11-15-generalizable-research-software-failure-catalog.md)
- [2026-11-28-oracle-normalization-and-portable-recovery](2026-11-28-oracle-normalization-and-portable-recovery.md)
- [2026-11-29-malformed-graph-diagnostic-contract](2026-11-29-malformed-graph-diagnostic-contract.md)
- [2026-12-05-test-source-syntax-and-replay-input-contract](2026-12-05-test-source-syntax-and-replay-input-contract.md)


- [2026-12-14-pdb-residue-identity-before-aggregation](2026-12-14-pdb-residue-identity-before-aggregation.md)

## Runtime and acceptance triage · December 17–20 / 运行与接收判读

Ask which layer the evidence answers before opening an incident or asking for a new receipt

| Situation / 情形 | Next check / 下一步 | Do not infer / 不推出 |
| --- | --- | --- |
| Configured slot is past, but no Run is visible / 已到配置时点，列表尚无 Run | Keep `NOT_OBSERVED` at the original cutoff; log a later visible Run separately, with its actual creation time and attempt / 保留原截点，迟见的 Run 另记实际创建时间和尝试 | Missed schedule, failure or measured queue delay / 漏跑、失败或已测得排队时间 |
| Run passed; artifact or nested verdict matters / Run 成功，仍需核对产物或内层结果 | Verify artifact bytes if recoverable; read the scoped nested verdict separately, including `REVIEW_REQUIRED` / 能取到原始产物就核对字节，并独立读内层结论 | Every check passed, or external acceptance / 每一项通过、外部机构认可 |
| Continuity passed or guarded apply returns `NO_MEANINGFUL_DELTA` / 连续性通过或已明确无实质变化 | Read back the retained accepted state; for an explicit no-delta outcome, do not look for a new per-run receipt / 回读已接受状态；明确无变化时不要求新回执 | A new acceptance, or failure just because no new receipt exists / 新接收，或仅因没有新回执判失败 |
| Guarded apply returns `APPLIED` / 明确已应用 | Require the matching Run and Attempt receipt plus the accepted commit and state on remote `main` / 核对同一 Run 和尝试的回执、接受提交和远端状态 | Scientific validity or tool-independent verification / 科学有效性或独立验收 |

Checked against the [December 17–19 scheduled receipt record](../DAILY_SELF_CHECK.md), the December 19 Daily and Continuity readbacks [50457148682](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50457148682) and [50474506969](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50474506969), and the runbook distinction corrected in [PR #146](https://github.com/lostlight530/life-science-ecosystem-lab/pull/146). Here `NO_MEANINGFUL_DELTA` is a source- and regression-backed rule, not a claim that these scheduled runs executed that branch. The [production runbook](../PRODUCTION_OPERATIONS.md) remains the operating authority

中文：保留原始截点和回执，不补写历史。12 月 19 日的连续性核验是复查既有接受状态，12 月 20 日手册修正的是无变化时的判定规则，不是新生产接收

### Worked cases / 对应案例

1. **Dec 17 — a late-visible Daily Run, not a failed morning job / 晚看到回执，不是上午任务失败**
   At 13:42 Shanghai the scheduled-run listing had no applicable Daily or Continuity Run. A later read found Daily [50003649030](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50003649030), created 07:46:02 UTC (15:46:02 Shanghai), and Continuity [50037713737](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50037713737), created 11:02:37 UTC (19:02:37 Shanghai), both successful. Keep the original `NOT_OBSERVED` and add the later receipt. Do not report the creation-to-slot difference as measured queue time
   中文：13:42 未见回执与后来两项成功可以同时为真；只记录看到什么、何时看到，不补写原截点

2. **Dec 19 — a green workflow did not remove a nested review / 外层通过，内层仍需复核**
   The [Daily project artifact](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50457148682/artifacts/17297297583) was recovered and byte-checked in the dated audit. It records 11/11 project checks, while the nested ecosystem preflight remains `REVIEW_REQUIRED`. The separate [Continuity run](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50474506969) verified the existing accepted state; its equal Knowledge Quality report digest is not a new acceptance receipt
   中文：父 Run、产物完整性和内层判定分列；连续性通过只证明已有状态复核通过

3. **Dec 20 — the runbook asked for a receipt the no-delta branch does not write / 手册要求了无变化分支不会生成的回执**
   [PR #146](https://github.com/lostlight530/life-science-ecosystem-lab/pull/146) corrected the handling of two routes. The [pinned lifecycle implementation](https://github.com/lostlight530/life-science-ecosystem-lab/blob/bd7a1b0e3572615093cd16a063d230c57a97988a/.github/runtime/life_science_ecosystem_lab/lifecycle/orchestrator.py#L77-L100) returns `NO_MEANINGFUL_DELTA` before the new receipt path is allocated; the [acceptance causality regression](https://github.com/lostlight530/life-science-ecosystem-lab/blob/bd7a1b0e3572615093cd16a063d230c57a97988a/tests/test_native_acceptance_causality.py) checks the stable repeat without new events or receipt. The contrast is `APPLIED`, where a new accepted commit and matching Run plus Attempt receipt must be read back. This is an implementation and regression contrast, not a new production invocation
   中文：明确无变化时回查已有接受状态；实际 `APPLIED` 才要求本轮新回执。本案例是手册修正和测试对照，不记作本日新接收

## December 21 · Equal Git trees do not imply equal job coverage / 同一源码树不等于同一执行范围

[PR #149](https://github.com/lostlight530/life-science-ecosystem-lab/pull/149) provides a fixed-source comparison for the earlier [conditional-job lesson](2026-11-04-cron-offset-observation-and-conditional-jobs.md). The PR head `fa0845f93e9e7215867cac3eab681cbeaff979db` and its merge commit `55f57ab4e3bf26a4e639c6e8b69284db7f322d23` reference the identical Git tree `886f2bbe9a3df269bd1050e0daa544fb2de31ddf`. Both Bio workflow parents reported success, but the actual job scopes differed:

| Run (attempt 1) | Event | Offline | Pinned field |
| --- | --- | --- | --- |
| [50722899171](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50722899171) | `pull_request` | [success](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50722899171/job/156519027542) | [success](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50722899171/job/156519027303) |
| [50724647805](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50724647805) | push to `main` | [success](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50724647805/job/156524560961) | [skipped](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50724647805/job/156524562549) |

As a negative control, classifying both field jobs as executed from the green parent plus tree equality misclassifies the push case. The [pinned job guard](https://github.com/lostlight530/life-science-ecosystem-lab/blob/55f57ab4e3bf26a4e639c6e8b69284db7f322d23/.github/workflows/life-science-bio.yml#L80-L81) excludes push, matching the observed job verdicts. In an audit join, keep source-tree identity separate from trigger and Run/Attempt/Job identity; a PR field pass does not become a main-push field execution

中文：相同源码树可以确认被比较的内容未变，不能确认两个事件执行了同一套 Job；反例是这次主干 push 的字段检查被条件跳过，而不是发生回归。只复核 Git 对象和 GitHub 元数据，未解包产物、未复跑字段检查，不据此判断科学有效、生产接收或外部登记

## December 23 — population framing precedes residue aggregation / 先验证模型边界，再聚合残基

At the pinned [baseline `d45716f`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/d45716f5f0e8c57c0dbd931f6ed002d1bdf74d19), the independent Bio Tool described its scope as the first model. The [wwPDB coordinate format](https://www.wwpdb.org/documentation/file-format-content/format33/sect9.html) specifies paired MODEL and ENDMDL records for multi-model structures. An offline bounded experiment on December 23 (Asia/Shanghai) tested six synthetic fixed-column PDB inputs: two valid controls, four contradictory or incomplete first-model boundaries. The old code reported PASS for all six, including a pre-MODEL atom and an explicit first-model atom aggregated together (two observed residues instead of an unambiguous first-model population). The new regression test executed against the old parser failed all four rejection assertions before the guard was added.

| Input condition | Old parser | Required bounded interpretation |
| --- | --- | --- |
| Implicit model, one valid CA | PASS / 1 | PASS / 1 |
| Explicit first MODEL + ENDMDL, subsequent model | PASS / 1 | PASS / 1 |
| Explicit model at EOF without ENDMDL | PASS / 1 | reject |
| Next MODEL before first ENDMDL | PASS / 1 | reject |
| ENDMDL without an explicit MODEL | PASS / 1 | reject |
| Unframed CA before explicit model, then another CA | PASS / 2 | reject |

The minimal correction checks framing only up to the first explicit ENDMDL, or accepts an implicit single model without a boundary record. It does not validate subsequent models, serial numbering across the ensemble, geometry, full sequence coverage, biological identity or accuracy. The updated [regression test](../../tests/test_bio_tool.py) binds the four negative controls to both the parser exception and a CLI failure without an output file. This generalizes the previous integer residue-identity lesson: a correct deduplication rule cannot make an ambiguous population valid. Inputs are constructed fixed-column controls, not real biological specimens or a scientific benchmark; no historical accepted data or native schedule is altered.

中文：模型边界先于残基身份和聚合；格式错误不能靠返回一个看似合理的计数掩盖，合法的隐式单模型和首个显式模型仍保持原行为。本次只验证首个模型的范围与 CLI 失败边界，不声称完整 PDB 校验、后续模型或生物学有效性

## December 24 — compare source identities before lossy projection / 有损投影前比较原始身份

At [main `ab25c60`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/ab25c60aec3d0cdfd43c26cc43ea99e154a61512), the selected C-alpha residue comparison happened after mapping any unrecognized three-letter residue name to `X`. Synthetic fixed-column controls on December 24 showed that MSE + SEC at the same chain, residue number and insertion code was reported as one duplicate, whereas ALA + GLY at the same key was rejected. The control with repeated MSE at one key correctly produced WARN / 1, and MSE + SEC at separate keys produced WARN / 2. Before the correction, the new targeted regression failed because the contradictory unknown-name case did not raise ValueError.

The minimal change retains raw selected residue names for duplicate consistency checking and defers `X` projection to the sequence summary. The [regression](../../tests/test_bio_tool.py) binds the collision rejection to the parser exception and CLI failure without output; distinct positions and identical unknown-name duplicates preserve their previous behavior. This is a software-contract counterexample to using a many-to-one projection as an identity test, not a biological assessment of modified amino acids, conformation or a full PDB validator.

中文：不同原始残基名称不能因为均投影为 X 就判作重复；先按已选 CA 记录及其链、位置与插入码核验原始名称一致性，再生成有损的观测序列。不扩大模型、构象、化学或科学验证范围

## Retrospective coverage · 2026-11-25 to 2026-12-10

Reviewed all 16 Asia/Shanghai review dates against the existing dated provenance at the pinned December 10 source. New lesson dates are evidence dates, not backdated publication dates. December 10 is partial at this review cutoff. Thirteen distinct dated lessons above are warranted; three dates have no separate lesson: Nov 25 (late Continuity resolves an existing cutoff distinction), Nov 30 (period-to-cutoff and eighth acceptance; retention/closure synthesized Dec 1), Dec 9 (bounded Daily and nine-event verification repeat established rules). Keep the original Nov 15 F01–F30 atlas and all earlier lessons unchanged; no duplicate raw archive or repeated experiment is implied.

Return to the [documentation map](../README.md) or [provenance index](../provenance/INDEX.md).

## December 26 · Domain independence and literal identity / 学科独立与原始身份

- [2026-12-26-domain-independence-and-literal-identity](2026-12-26-domain-independence-and-literal-identity.md) — source-based synthesis of the experimental prototype, category migration, and three same-identity/aggregate false-acceptance controls; the original [domain alignment correction](../PROVENANCE.md#december-26--domain-alignment-current-contract-audit) remains the evidence owner.

## December review through 2026-12-26 / 十二月经验增量复核

This is a partial calendar-month review, not a December closure or additional execution census. Retain the earlier December dated lessons and later in-place transfer cases. The December 11 source recovery and byte-limit controls extend the existing [independent execution scope](2026-12-06-independent-execution-scope-and-reference-labels.md) and [candidate-relative method transfer](2026-11-26-candidate-relative-binding-and-method-transfer.md) lessons; the exact input/output evidence remains in the [December 11 provenance entry](../PROVENANCE.md#december-11--independent-experimental-suite-recovery-and-component-boundary-replay). The December 21 bio.tools output-label readback in [PR #149](https://github.com/lostlight530/life-science-ecosystem-lab/pull/149) is metadata-only, already covered by the acceptance/discovery distinction and the [Bio Tool guide](../../bio_tool/README.md); it did not warrant a new record of scientific acceptance. December 23–25 parser and Evidence diagnostic transfers are retained above and in the [November 29 lesson's explicitly dated additions](2026-11-29-malformed-graph-diagnostic-contract.md). Only the new integrated domain/identity lesson is added; do not duplicate the existing runtime observations, negative controls or frozen files.

中文：十二月截至 26 日按证据转移价值复核，不提前结月；既有经验及后续原位补充继续有效，新增一份学科独立与原始身份经验，不重复归档每天运行记录
