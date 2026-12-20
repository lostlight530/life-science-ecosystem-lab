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

## Retrospective coverage · 2026-11-25 to 2026-12-10

Reviewed all 16 Asia/Shanghai review dates against the existing dated provenance at the pinned December 10 source. New lesson dates are evidence dates, not backdated publication dates. December 10 is partial at this review cutoff. Thirteen distinct dated lessons above are warranted; three dates have no separate lesson: Nov 25 (late Continuity resolves an existing cutoff distinction), Nov 30 (period-to-cutoff and eighth acceptance; retention/closure synthesized Dec 1), Dec 9 (bounded Daily and nine-event verification repeat established rules). Keep the original Nov 15 F01–F30 atlas and all earlier lessons unchanged; no duplicate raw archive or repeated experiment is implied.

Return to the [documentation map](../README.md) or [provenance index](../provenance/INDEX.md).
