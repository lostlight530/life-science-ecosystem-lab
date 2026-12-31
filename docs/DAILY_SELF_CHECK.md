# Daily Research Self-Check — Institutional Defaults vs Project Custom

The repository executes one scheduled, **read-only** GitHub Actions workflow with **two completely separate jobs, configurations, reports and Artifacts**. This is a scheduled research-software health *check*, not a new fourth software product, an automatically accepted scientific result or an external platform's own official monitor.

## Schedule and behavior

- **Daily at 01:41 UTC** (09:41 Asia/Shanghai), plus optional manual `workflow_dispatch`
- On pull requests the institutional checker runs **only its own offline contract tests**, avoiding unrequested contacts to external institutions
- The institutional job runs `tests/test_institutional_selfcheck.py`; project-manifest and LifeMonitor repository-config tests run in the sibling project job. There is no `needs` dependency between jobs, so a project-only contract failure cannot suppress scheduled institutional observations
- On actual schedule (or manual dispatch with `live_public_institutions: true`) the institutional job makes at most six bounded, anonymous, read-only GET requests against exact allowlisted public service URLs, without following redirects, access tokens or user account state
- The custom job verifies local file SHA-256s, three established root-distribution CLI entrypoints, the current source/topic and scientific metadata rules,  root Python regression tests, docs links, RO-Crate structure, publication boundary, accepted Git state, knowledge map and graph, and Knowledge Quality
- Two jobs have `contents: read`, independent results and **no production writes**, no external registration, no privileged Agent execution and no user credentials
- These scheduled jobs are not downstream of the pull-request gate and are not prerequisites for it. Their separate concurrency group and lack of cross-job `needs` keep institutional observation available when a project-local check fails

## Institutional public defaults (external reference plane)

**Location:** `checks/institutional/defaults.json` and `checks/institutional/README.md` only. These are *maintainer-curated official public URLs*, **not authentic copies of the institutions' files or settings**. Any official change still requires verifying the live upstream authoritative document.

Monitored public pointers: LS Login, WorkflowHub, LifeMonitor, OpenEBench, FAIRDOMHub and bio.tools. An entry's HTTP 200 only establishes that one public GET response was observed; 3xx, 401/403, 5xx and temporary transport errors are recorded without converting them into unsupported service-availability or registration verdicts. The daily JSON explicitly lists the unverified claims.

**Daily report:** `build/daily-selfcheck/institutional-defaults/report.json` → Artifact `institutional-defaults`, 30 days

This is **not** LifeMonitor's own recurring test monitoring, official WorkflowHub enrollment, LS Login account authorization, bio.tools curation, official uptime monitoring or an OpenEBench benchmark result.

## Our project custom contract (repository authority plane)

**Location:** `checks/project/manifest.json` and `checks/project/README.md`; these are **our files**. They define required software paths, workflow links and metadata acceptance checks, and cannot include `checks/institutional/`.

**Daily reports:** `build/daily-selfcheck/project-custom/*` → Artifact `project-custom`, 30 days

This job fails if a mandatory local file is missing/unsafe, one of the three established root-distribution CLI entrypoints disappears, a source/metadata/documentation contract fails, accepted state or graph validation fails, or repository regression tests fail. It does **not** mark project compliance based on whether a remote institution returned HTTP 200. It uses the previously agreed native three assets and accepted `data/` without changing them. It does not install or execute the separate experimental Research Workflows suite; that package has its own read-only CI.

## Reproduce both checks locally

```sh
PYTHONPATH=.github/runtime:. python -m evidence.daily_selfcheck institutional --catalogue checks/institutional/defaults.json --output build/daily-selfcheck/institutional-defaults/report.json
PYTHONPATH=.github/runtime:. python -m evidence.daily_selfcheck project --root . --manifest checks/project/manifest.json --output build/daily-selfcheck/project-custom/file-contract.json
PYTHONPATH=.github/runtime:. python -m unittest discover -s tests -p 'test_institutional_selfcheck.py' -v
PYTHONPATH=.github/runtime:. python -m unittest discover -s tests -p 'test_project_selfcheck.py' -v
```

The first command is intentionally offline by default. To observe the six public endpoints, add `--live` deliberately.

GitHub Actions run log and 30-day artifacts are the operational receipt. Daily recurrence is proved only after actual scheduled runs are recorded: successful one-off CI and a cron expression alone are not evidence that a day-after-day scheduled run already occurred. Scheduled GitHub Actions may be delayed.

## Ownership, change control and non-claims

- **External publisher:** owns its specification, institutional policy, uptime status, identity and service registration
- **This project:** owns its manifest, self-check implementation, public scientific software and accepted Git state
- **Independent Agent/human reviewer:** can suggest edits through reviewed PR, but no automatic acceptance or custom overwrite of institutional settings
- **Known limitation:** a metadata preflight or successful bounded regression suite is still not experimental biological validation or acceptance by an external registry
- **Non-goal:** mixing official, custom, synthetic and real observations into a single undifferentiated PASS

The independent existing `life-science-continuity.yml` daily accepted-state check remains in place; this new daily self-check complements it rather than replacing its original production-state role.

## Custom does not mean a research-profile selector

`Project Custom` means that this repository owns a reviewed check registry and built-in implementations. The daily workflow always executes the mandatory project assurance set. It does not select `native`, `protein_structure` or any future research subject, and it does not collect or persist research evidence. Research source/topic selection belongs to the separate Knowledge Workflow profile contract

## 2026-10-19 engineering revision — deterministic custom execution ledger

The custom job now delegates its existing validation commands to `evidence.daily_custom_runner` and a project-owned `checks/project/daily_checks.json` registry. This is an **Evidence Tool execution helper**, not a new standalone product or an Agent runtime.

- **Algorithm:** frozen identifier → reviewed built-in argv → independent bounded subprocess → normalized result → final blocking/advisory verdict
- **No dynamic shell:** registry data cannot change executable commands, endpoints, source approval, production persistence or the institutional reference catalogue
- **Failure completeness:** an early regression/metadata/state failure is recorded without silently suppressing later checks; `TIMEOUT` and `ERROR` remain distinct from validator `FAIL`
- **Unconditional artifact attempt:** the existing `if: always()` upload preserves the custom execution report and any intermediate diagnostics even when the final custom job fails
- **Extensibility:** additional optional check implementations require new explicitly reviewed Python command-catalogue entries and tests; the manifest may only select registered IDs and severity constrained by the code
- **Non-claims:** a check exit status is a software execution verdict, not biological ground truth, third-party approval, or an independent scientific review

For a local reproduction run:

```sh
PYTHONPATH=.github/runtime:. python -m evidence.daily_custom_runner --root . --registry checks/project/daily_checks.json --output build/daily-selfcheck/project-custom/execution-report.json
```

The original institutional/public job, its fixed allowlist, `NOT_RUN_OFFLINE` behavior and project/official separation remain unchanged. The runner reports actual `observed_at`, tested SHA, Git ref, head/base refs, workflow ref and run identifiers where available; it deliberately does not infer the nominal scheduled start from the cron expression. GitHub Actions' scheduled run creation time, observation timestamp and intended cron time require separate measurements for delay analysis. No check result is committed as a new accepted research event.

## Dated longitudinal audit (separate from configuration)

The [2026-10-16 to 2026-10-30 native daily quality ledger](provenance/NATIVE_DAILY_QUALITY_2026-10-30.md) records each actually visible scheduled self-check and continuity run with its GitHub Run ID, local day, observed UTC creation time and final outcome. It confirms **twelve observed scheduled two-plane self-check executions**, all completed successfully within that observation; it does **not** claim twelve independent scientific productions, uninterrupted expected scheduling, or independently verified institution availability. The October 30 observation preceded the next nominal daily cron and is therefore explicitly partial. No schedule or check implementation is changed by this documentation note.

## 2026-12-05 scope and interpretation

Project manifest presence checks include experimental Workflows and contribution surfaces; its separate CI remains independent. The mandatory three root commands and eleven check IDs are unchanged. Distinguish the execution ledger PASS from the semantic ecosystem preflight REVIEW_REQUIRED; inspect the embedded report before drawing external conclusions. Institutional probe reachability is not specification review: see the monthly/change-triggered review policy in [institutional references](../checks/institutional/README.md).


## 2026-12-12 observed execution — separate daily receipts

Reporting date: 2026-12-12 Asia/Shanghai. The following records are actual GitHub Actions executions against main commit `b20ef0da938434930dc13f9f7f9c9a4ad702df38`; the UTC run-creation timestamps fall on December 11 UTC and must not be relabelled as UTC December 12.

| Execution | Run / observed UTC | Result supported by log | Retained artifact |
|---|---|---|---|
| Institutional defaults + project custom self-check | [48832919354](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48832919354) · 2026-12-11 17:08 UTC | Both jobs completed. Institutional contract suite: 5 tests passed; project custom runner: 11 checks PASS, 0 failures. | [institutional-defaults](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48832919354/artifacts/16550370461) · [project-custom](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48832919354/artifacts/16548211098) |
| Bio Tool independent data processing | [48844566561](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48844566561) · 2026-12-11 18:11 UTC | Pinned-source field audit verified six samples; offline FASTA and PDB CWL paths completed successfully. This is bounded file-quality and workflow evidence, not protein prediction or biological validation. | [pinned-field](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48844566561/artifacts/16553934937) · [offline-audit](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48844566561/artifacts/16554643866) |
| Accepted knowledge continuity | [48874872935](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48874872935) · 2026-12-11 21:01 UTC | Accepted state valid; knowledge provenance and content verified; 17 entities, 9 events, 26 relations; KNOWLEDGE_QUALITY_PASS. | [accepted-knowledge-continuity](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48874872935/artifacts/16567414839) |

### Interpretation and limits

These three scheduled executions cover different control surfaces and must not be collapsed into one scientific result. The institutional job is a bounded public read-only check; the project job validates repository-owned contracts; the Bio Tool run checks pinned examples and offline CWL processing; the continuity run checks the accepted local knowledge state and its provenance graph. A successful run proves only the checks and scope recorded in its own log.

This entry is a documentation-level dated observation. It does not create new accepted biological data, change the accepted knowledge state, amend a scientific contract, claim external institutional acceptance, or assert uninterrupted daily scheduling. Preserve the original Actions runs and artifacts as the primary execution receipts.

## 2026-12-13 observed execution — Daily and Continuity

Reporting date: 2026-12-13 Asia/Shanghai. Pinned main [`ea0e1416d85eddb9ddc965ee6daf597ea5b3944b`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/ea0e1416d85eddb9ddc965ee6daf597ea5b3944b), tree `f0ab20daad053e3fb1bb82135f62289841a8cb1d`; read-only GitHub Run, attempt-1 Jobs and Artifact metadata checked by 2026-12-13T08:03Z. Both observed scheduled Runs were created on December 12 UTC and December 13 Asia/Shanghai.

| Execution | Run / creation time (UTC) | Attempt-1 Jobs / Steps | Provider Artifact metadata |
|---|---|---:|---|
| Institutional defaults and project custom self-check | [48995267154](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48995267154) · 2026-12-12 16:04:34Z | 2 / 16 succeeded; institutional [150698844818](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48995267154/job/150698844818) and project custom [150698845381](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48995267154/job/150698845381) | [institutional-defaults](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48995267154/artifacts/16625905114) · [project-custom](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48995267154/artifacts/16624444677) |
| Accepted knowledge continuity | [49018310867](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49018310867) · 2026-12-12 19:47:52Z | 1 / 9 succeeded; [150773616876](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49018310867/job/150773616876) | [accepted-knowledge-continuity](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49018310867/artifacts/16635188729) |

The scheduled parents and all three returned Jobs completed successfully. Artifact records were visible and unexpired at retrieval; original ZIP bytes and report contents were not independently recovered. Parent, Job and Step states do not establish individual public endpoint outcomes, institutional acceptance or new scientific results. This entry covers only Daily and Continuity, not a Bio or Knowledge collection execution, a production write, an expected-cadence denominator, or dispatch/queue timing. December 12 receipts above retain their original scope and clocks.

## 2026-12-14 observed execution — Continuity and Daily cutoff

Reporting date: 2026-12-14 Asia/Shanghai. Pinned [main](https://github.com/lostlight530/life-science-ecosystem-lab/commit/de96670066bbe4219855ff97ec8eb88178c519de), tree `db6f24d76d9e9dfc9735ccacc33d580a93e37e86`. Scheduled list rechecked at `2026-12-14T09:19:39.980Z` UTC; the list was filtered by each Run's creation timestamp, not by its Git commit date.

| Execution | Run / creation time (UTC) | Attempt 1 Jobs and Steps | Provider Artifact metadata |
|---|---|---|---|
| Accepted knowledge continuity | [49151782413](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49151782413) · 2026-12-13 19:13:14Z (12-14 03:13:14 in Shanghai) | One [verify Job](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49151782413/job/151200081761), nine returned steps succeeded | [16692186037](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49151782413/artifacts/16692186037), visible and unexpired |
| Institutional/project Daily | NOT_OBSERVED_AT_CUTOFF for Shanghai 2026-12-14 | The latest visible [49125066102](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49125066102) was created 2026-12-13 15:01:43Z (12-13 23:01:43 in Shanghai); two jobs and 16 steps succeeded: [project custom](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49125066102/job/151114837384) and [institutional defaults](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49125066102/job/151114837563) | [16681016612](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49125066102/artifacts/16681016612), [16680762361](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49125066102/artifacts/16680762361), visible metadata from the older Run, not this reporting date |

Both native runs reported head `de96670066bbe4219855ff97ec8eb88178c519de`; their Run start timestamps matched the creation timestamps shown above. The latest visible Daily is an additional late December 13 execution, not a rerun of the December 13 receipts above or evidence that the December 14 schedule failed. The visibility of the Continuity Artifact does not establish the bytes or contents of that particular ZIP.

In a separate local read-only replay of the pinned main, state, knowledge, graph and Evidence Tool quality checks passed (17 entities, 9 events, 26 relations). Seven targeted documentation and chronology regression tests passed. This is a separate execution against retained files; it is not the remote Run or production acceptance. No change was made to accepted data, schedules, or scientific conclusions.

## 2026-12-15 Shanghai creation-date observation — Daily, Knowledge and Continuity

Pinned [main](https://github.com/lostlight530/life-science-ecosystem-lab/commit/575c3959d386eb5e7bf127b22dfe82c1921d1296); the current visible Run census was read on December 15 UTC through 14:22:43.894Z. The previous December 14 observation remains at its original cutoff.

| Execution | Run / UTC creation | Shanghai creation date and time | Attempt-1 Job evidence | Recovered Artifact |
|---|---|---|---|---|
| Daily institutional/project | [49333817694](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49333817694) · 12-14 16:22:13Z | 12-15 00:22:13 | Project [151809981198](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49333817694/job/151809981198) and institutional [151809981612](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49333817694/job/151809981612), success | 16781800253 / 16781130458 |
| Native Knowledge | [49374686652](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49374686652) · 12-14 19:36:52Z | 12-15 03:36:52 | Validate [151956644745](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49374686652/job/151956644745) and apply [151956884852](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49374686652/job/151956884852), success; failure diagnostics step skipped | 16800762652 |
| Accepted knowledge Continuity | [49393085029](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49393085029) · 12-14 21:07:47Z | 12-15 05:07:47 | Verify [152022267649](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49393085029/job/152022267649), success | 16809567909 |

All four ZIP digests independently match provider metadata. Daily tested head `35d65971871fb1b172d33e6adea9f0584f25d6f5`; project report binds Run/Attempt 49333817694-1, 63/63 manifest paths PRESENT, 11/11 checks PASS and zero blocking/advisory execution failures. Ecosystem preflight remains REVIEW_REQUIRED, not external registration. Institutional report contains six probes: LS Login 301, WorkflowHub/FAIRDOMHub 200, OpenEBench/bio.tools 206, and LifeMonitor INCONCLUSIVE_NETWORK (URLError). A successful Job did not turn the latter into an observed HTTP status or prove service outage.

The Daily quality report is bound to the previous accepted knowledge digest `daef2e7a8bce736381929a38c2a3bbe77091207a9fcdbd5edfcb172885a987d0`; the later Knowledge and Continuity reports bind the new digest `0c325cbdae1d65c6cc54f69bb229750850deb3eb2bf0e6da615d0e0d6c09eefb`. The latter two quality files are byte-identical and match a new isolated local structural audit. Both report types remain bounded software checks, not relevance labels or scientific validation. The native APPLIED receipt uses logical date December 14, not the Shanghai creation date December 15. Do not backfill the prior Shanghai cutoff, infer an exact intended scheduler occurrence/queue cause from creation time, or count the two Job planes as two scheduled parent runs. No new native dispatch or production write by the external reviewer. See [Provenance](PROVENANCE.md) for the source-content contrast and independent replay.

## 2026-12-16 Shanghai creation-date observation — Daily and Continuity

GitHub Run, attempt-1 Job and Artifact metadata read at 06:31 UTC on December 16. Both scheduled runs used [main `8d33a1eb`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/8d33a1eb27582d79b2d723d6b01ca260fd8d2120), tree `1179c0e12706234cdf8512756b82acb1e40025f1`

| Execution | Run / creation time UTC (Shanghai) | Attempt 1 | Artifact metadata |
|---|---|---|---|
| Daily institutional/project | [49644860804](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49644860804) · 2026-12-15 20:53:30Z (12-16 04:53:30) | [Institutional Job](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49644860804/job/152901380784) and [project Job](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49644860804/job/152901381549) succeeded | [16928734087](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49644860804/artifacts/16928734087), [16928519573](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49644860804/artifacts/16928519573) |
| Accepted knowledge Continuity | [49684039760](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49684039760) · 2026-12-16 00:30:38Z (12-16 08:30:38) | [Verify Job](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49684039760/job/153040598275) succeeded | [16946993747](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49684039760/artifacts/16946993747) |

All three Artifact records were visible and unexpired; their ZIP bytes were not independently recomputed. Continuity checks existing accepted state; the latest stored [APPLIED receipt](../data/receipts/gh-49374686652-1.json) still belongs to the December 14 logical date. No December 16 production acceptance, individual institutional probe result or scheduler delay cause is inferred from these receipts

### December 16 later-run readback / 12 月 16 日晚间运行回读

Read separately on December 17 through `2026-12-17T05:37:07.717Z` UTC (13:37 Beijing). The earlier December 16 cutoff above is unchanged. The two later executions below were created on December 16 Shanghai time, not December 17. Both used [main `a73c6c9`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/a73c6c9bb56260b0b4007e9d2292c3298a3530ab), tree `e00d895c6faad019eed598af312ca9d6b2e92784`

| Scheduled execution | Creation UTC / Shanghai | Attempt 1 | Recovered ZIP |
|---|---|---|---|
| [Daily 49801175807](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49801175807) | 12:53:15Z / 20:53:15 | [Institutional 153433434273](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49801175807/job/153433434273) and [Project 153433435494](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49801175807/job/153433435494), success | [17000998402](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49801175807/artifacts/17000998402), [17001755242](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49801175807/artifacts/17001755242) |
| [Continuity 49832991689](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49832991689) | 15:28:03Z / 23:28:03 | [Verify 153545736705](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49832991689/job/153545736705), success | [17016571312](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49832991689/artifacts/17016571312) |

The three retrieved ZIPs matched GitHub's SHA-256 metadata. The project report binds the scheduled Run/Attempt to the tested head: 11/11 checks passed, with zero blocking or advisory execution failures. All 63 reported file digests and byte lengths recomputed against pinned Git objects. The nested ecosystem preflight separately returned `REVIEW_REQUIRED`. The institutional receipt contains LS Login 301, WorkflowHub and FAIRDOMHub 200, OpenEBench and bio.tools 206, and LifeMonitor `INCONCLUSIVE_NETWORK` (URLError, no HTTP status observed). A successful job does not establish infrastructure registration or prove an outage

Accepted-state, knowledge and graph checks passed locally (17 entities, 26 relations, 10 events). Both native Knowledge Quality payloads and the local replay were byte-identical, binding the retained knowledge digest `0c325cbdae1d65c6cc54f69bb229750850deb3eb2bf0e6da615d0e0d6c09eefb`, with 26 fragments and 3 topics. Local repository, Framework and Research Workflows suites passed 354, 39 and 5 tests respectively. This is structural replay on one pinned state, not a new scientific result, an independent organization review, or evidence that every native workflow ran

At the readback cutoff the schedule-filtered list for creation since December 17 00:00 Shanghai (December 16 16:00 UTC) was empty. This means `NOT_OBSERVED` in that window, not failed, skipped, or never executed. No new native Knowledge acceptance was observed; the latest stored APPLIED receipt remains [gh-49374686652-1](../data/receipts/gh-49374686652-1.json), logical date December 14. The late executions are additional run receipts, not additional logical-day acceptances. No workflow was dispatched and no production data, registry or scheduler was modified

### December 17 — repository-lifetime schedule census and cause boundary / 建仓至今调度对账与归因边界

The repository was created on October 16 at 10:35:54 UTC (18:35:54 Shanghai); the [initial commit](https://github.com/lostlight530/life-science-ecosystem-lab/commit/00009a38bc136a7c245270770b005e4e102a870d) followed two seconds later. The table separates the first cron-bearing revision on main from the earliest GitHub-visible scheduled Run. All dates and times in this table are Asia/Shanghai

| Workflow | Earliest cron-bearing revision | First visible scheduled Run | Visible scheduled successes |
|---|---|---|---:|
| Knowledge | Oct 17 01:23:25 · [4da98fac](https://github.com/lostlight530/life-science-ecosystem-lab/commit/4da98face909e7218c42ff6f5ef35782a4165e15) | Oct 19 17:03:15 · [39227185707](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/39227185707) | 9 |
| Continuity | Oct 17 11:35:43 · [2a028cff](https://github.com/lostlight530/life-science-ecosystem-lab/commit/2a028cff4409a5a43f0ce1b00e5388be3ae833c1) | Oct 17 16:38:07 · [39018100269](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/39018100269) | 60 |
| Daily Self-check | Oct 17 13:46:01 · [ba1bb10a](https://github.com/lostlight530/life-science-ecosystem-lab/commit/ba1bb10a56626d0d9318925311a2183b9053dbc7) | Oct 18 14:36:06 · [39104619997](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/39104619997) | 59 |
| Bio QA | Oct 17 11:59:12 · [38ce35f9](https://github.com/lostlight530/life-science-ecosystem-lab/commit/38ce35f97431f6de78212a3440e7fee7d2d216f5) | Oct 23 15:33:21 · [39918537642](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/39918537642) | 8 |

The GitHub API scheduled-run census ([page 1](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&per_page=100&page=1), [page 2](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&per_page=100&page=2)) returned 100 + 36 visible Run IDs and 136 successful conclusions. Grouping by Shanghai creation date since each first visible Run, through Dec 17: Daily has no visible Run on Dec 1, 11, 14 or 17 and two on Dec 13 and 16; Continuity has no visible Run on Dec 1, 9 or 17 and two on Dec 16. These are creation-date buckets, not intended cron slots, retry counts or production acceptances. Before the schedule was defined the corresponding cadence is not applicable

**Dec 17 cutoff:** At approximately 05:42:17 UTC (13:42 Beijing), Daily and Continuity were active. Their configured points were 01:41Z and 04:17Z (09:41 and 12:17 Beijing). The visible scheduled-run query since 16:00Z on Dec 16 (midnight Shanghai) was empty. This is `NOT_OBSERVED` as of the cutoff, not a measured queue delay or a failed Job. The late Dec 16 receipts remain successful observations in their original buckets

**Provider-side hypothesis — UNRESOLVED:** With both workflows still active and their definitions unchanged across the latest inspected documentation-only delta, a provider-side schedule or run-list delay is plausible. This is not a measured probability. [GitHub's schedule documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) describes schedule delay or dropped queued jobs under high load in general; it does not identify this repository or date. The nearest relevant [GitHub Status incident](https://www.githubstatus.com/incidents/d3qyz0m9fr1n) concerned Docker downloads on Actions runners from Dec 16 21:05 to 21:48 UTC (Dec 17 05:05–05:48 Beijing). Its published window ended before both configured points and does not establish a matching scheduler outage. Historical retention or incomplete visibility cannot be ruled out; there is no evidence of a repository job failure for a Run that has not been seen

Evidence needed to advance attribution: a GitHub receipt or support confirmation tying the exact workflow and expected occurrence to a Run, or a matching incident with scheduler scope and comparable uncoupled controls. If a Run appears later, append its actual creation time, event, attempt and conclusion without overwriting this cutoff. A late record alone does not establish which configured occurrence generated it

中文：先记录工作流何时入仓、何时首次出现回执，再把配置点与实际创建时刻分别登记；12 月 17 日截至 13:42 两个日任务未见新回执，平台侧延后或可见性问题是候选解释，不是已证实根因；官方 Docker 事件的时段和故障环节与本次待核项不匹配；保留原观察、失败边界与生产接受日期，不补跑、不改调度或正式数据

### December 17 — inferred historical slot alignment / 历史计划时点推定配对

Separate inference, not a revision of the creation-date census above. Re-read the two scheduled-run pages on December 17 around 05:45 UTC; 136 visible rows, unchanged in size. Reviewed the cron-bearing revisions on main: the Daily and Continuity definitions retain 01:41 UTC and 04:17 UTC respectively. The start date is the first nominal slot after the corresponding initial definition (Daily Oct 18, Continuity Oct 17); stop after the Dec 16 nominal slot. Dec 17 remains a separate open observation window

**Rule:** For each visible Run of the same workflow, assign it provisionally to the most recent configured slot no later than `created_at`; equivalently, subtract the configured UTC minutes after midnight, floor to a UTC day, and add the minutes back. This assumes the Run is from a slot in the previous 24 hours. It does not assert that the scheduler intended that occurrence. Keep original UTC timestamps, convert creation and slot separately to Shanghai time, report collisions as ambiguous, and never assign a Run from another workflow. Elapsed differences below are conditional on that pairing, not measured queue latency

| Workflow | Nominal Shanghai slots through Dec 16 | Visible Runs | Distinct inferred slots | Collisions | No inferred counterpart under this rule |
|---|---:|---:|---:|---:|---|
| Daily | 60 | 59 | 59 | 0 | Dec 3 |
| Continuity | 61 | 60 | 60 | 0 | Dec 3 |

Examples cover every historical creation-day gap reported above, plus the Dec 16 duplicate-bucket check. All times below are Shanghai time

| Workflow | Candidate configured slot | Actual visible Run and creation | Difference if paired |
|---|---|---|---:|
| Daily | 12-01 09:41 | [46710652933](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/46710652933) · 12-02 02:05:19 | 16:24:19 |
| Continuity | 12-01 12:17 | [46763562484](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/46763562484) · 12-02 06:48:23 | 18:31:23 |
| Continuity | 12-09 12:17 | [48368467605](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48368467605) · 12-10 02:00:03 | 13:43:03 |
| Daily | 12-11 09:41 | [48832919354](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48832919354) · 12-12 01:08:40 | 15:27:40 |
| Daily | 12-14 09:41 | [49333817694](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49333817694) · 12-15 00:22:13 | 14:41:13 |
| Daily | 12-15 09:41 | [49644860804](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49644860804) · 12-16 04:53:30 | 19:12:30 |
| Continuity | 12-15 12:17 | [49684039760](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49684039760) · 12-16 08:30:38 | 20:13:38 |

The later Dec 16 Runs remain candidates for Dec 16 at 09:41 and 12:17, while the two earlier Dec 16 Runs fall before the same-day slots and are candidates for Dec 15. This explains the apparent double creation-date buckets under the rule; it does not add or erase any GitHub Run

**Sensitivity and provider evidence:** if a Run were over 24 hours late, the same observations allow other pairings. The first Dec 4 Daily and Continuity Runs could instead follow Dec 3's nominal slots by 24:51:26 and 25:03:14, respectively, leaving different later slots unmatched. We did not impute those alternatives. [GitHub's Dec 2 incident](https://www.githubstatus.com/incidents/121bhnw0ptrb) reports Actions startup delay or loss from roughly Dec 2 16:00 to 19:42 UTC (Dec 3 00:00–03:42 Beijing); it precedes both Dec 3 nominal slots, and no affected-run or scheduler receipt connects this repository to it. Platform delay remains plausible; membership, actual queue latency and the historical cause remain **UNRESOLVED**

中文：按创建日空缺和按配置时点推定的空缺是两张账。最邻近时点模型下，Daily 与 Continuity 都有 12 月 3 日候选残差；如果允许超过 24 小时，缺口可能移到别的日期。因此不把它写成「12 月 3 日漏跑」，也不把官方事件当成单仓根因


### December 17 — scheduled receipts found after the original cutoff

The original Dec 17 13:42 Shanghai `NOT_OBSERVED` snapshot above remains unchanged. A Dec 18 readback found two later visible successful scheduled runs on main `59a8d1e01a037f720c91bbba24fa0cb745e38713`; all timestamps below are UTC

- Daily [run 50003649030](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50003649030), attempt 1, created `2026-12-17T07:46:02Z`, GitHub run start `2026-12-17T07:46:02Z`; successful Jobs `154135709489`, `154135709770`; artifact metadata `17093205003` (`2026-12-17T07:46:27Z`), `17092511466` (`2026-12-17T07:46:34Z`)
- Continuity [run 50037713737](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50037713737), attempt 1, created `2026-12-17T11:02:37Z`, GitHub run start `2026-12-17T11:02:37Z`; successful Jobs `154251540561`; artifact metadata `17106258676` (`2026-12-17T11:02:49Z`)

These receipts establish workflow, Job and artifact metadata—not which nominal slot produced a run, queue latency, artifact-byte replay, or production acceptance. No schedule or production asset was changed


### December 18 — scheduled receipt checkpoint / 12 月 18 日计划回执截面

At `2026-12-18T03:20:42.470Z` UTC (11:20:42 Shanghai), the [visible scheduled Actions API](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&per_page=100&page=1) reported 138 runs. The newest 100 visible rows contained no Dec 18 creation. Latest overall [run 50037713737](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50037713737), `2026-12-17T11:02:37Z`, `success`; latest Bio QA in this page [run 48844566561](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/48844566561), `2026-12-11T18:11:34Z`, `success`; latest Knowledge in this page [run 49374686652](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49374686652), `2026-12-14T19:36:52Z`, `success`

| Workflow | Nominal Shanghai slot | State at this readback |
| --- | --- | --- |
| Daily | Fri Dec 18 09:41 | Due, `NOT_OBSERVED` |
| Bio QA | Fri Dec 18 10:19 | Due, `NOT_OBSERVED` |
| Continuity | Fri Dec 18 12:17 | `NOT_DUE` |
| Knowledge | Mon Dec 21 11:23 | `NOT_DUE` |

只做调度回执观测；未见回执不意味着漏跑或运行失败。未触发任务、复验产物或更改生产数据；迟到、列表可见性及平台丢弃仍需分别举证

### December 18 — scheduled receipts observed after the morning checkpoint

A separate [scheduled Actions census](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&per_page=100&page=1) read at approximately `2026-12-18T11:30Z` (19:30 Shanghai) returned 141 distinct Run IDs across two pages, all with a successful conclusion: 61 Daily, 62 Continuity, 9 Bio QA and 9 Knowledge. This is three additional visible receipts compared with the morning checkpoint, which is retained as observed at its original cutoff

All three later receipts report event `schedule`, attempt 1 and the same [main commit](https://github.com/lostlight530/life-science-ecosystem-lab/commit/ade5bedb4911927e18986cf863cc620d605531de), tree `bb37c142cb212a3800b7e3c7bc45b1907f7b3bce`

| Workflow | Run | Run creation, UTC / Shanghai | Successful Jobs | Listed Artifact metadata |
| --- | --- | --- | --- | --- |
| Daily Self-check | [50246225199](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50246225199) | 07:12:45Z / 15:12:45 | [154970419059](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50246225199/job/154970419059), [154970419302](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50246225199/job/154970419302) | [17203959195](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50246225199/artifacts/17203959195), [17204278488](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50246225199/artifacts/17204278488) |
| Bio QA | [50255270808](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50255270808) | 08:16:33Z / 16:16:33 | [155000150469](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50255270808/job/155000150469), [155000150895](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50255270808/job/155000150895) | [17208242480](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50255270808/artifacts/17208242480), [17208675922](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50255270808/artifacts/17208675922) |
| Continuity | [50277822445](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50277822445) | 10:38:08Z / 18:38:08 | [155076143748](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50277822445/job/155076143748) | [17218870238](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50277822445/artifacts/17218870238) |

The five Jobs and their 43 listed steps concluded successfully. Artifact presence and expiry status were read from provider metadata; ZIP bytes and payload digests were not independently checked. The latest Knowledge run remained [49374686652](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49374686652). The later receipts are observations, not a new production acceptance, a scheduler delay attribution or evidence of the cause of prior gaps

### December 19 — scheduled receipt and artifact replay

The evening audit pinned [main `b4130d9`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/b4130d9857fa7a4502f8899c7bff41ca6c78d3ac), tree `5f8a7a9f782868d55875589effeea68e66185a70`. Both observed parents used that head on `main`, event `schedule`, attempt 1 and conclusion `success`. Times below are provider-reported creation, not an inferred cron pairing or queue delay

| Native workflow | Run | Creation UTC / Shanghai | Successful Jobs | Recovered ZIPs |
| --- | --- | --- | --- | --- |
| Daily Self-check | [50457148682](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50457148682) | Dec 19 06:57:59Z / 14:57:59 | [Project 155688183914](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50457148682/job/155688183914), [Institutional 155688184054](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50457148682/job/155688184054) | [Project 17297297583](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50457148682/artifacts/17297297583), [Institutional 17296773201](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50457148682/artifacts/17296773201) |
| Continuity | [50474506969](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50474506969) | Dec 19 10:08:48Z / 18:08:48 | [Verify 155742778086](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50474506969/job/155742778086) | [Continuity 17304192370](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/50474506969/artifacts/17304192370) |

All 25 listed Steps succeeded. All three recovered ZIPs opened and their independently computed byte digests matched GitHub metadata and the respective job upload logs. The project report binds the tested SHA and scheduled attempt, reports 11/11 checks with no advisory or blocking failures, and lists 63 file checks. The nested ecosystem preflight remains `REVIEW_REQUIRED`. The separate institutional report shows LS Login 301, WorkflowHub 200, OpenEBench, FAIRDOMHub and bio.tools 206, and LifeMonitor `INCONCLUSIVE_NETWORK` (`URLError`, no HTTP status observed); those responses do not establish registry acceptance or service outages

Daily and Continuity both report `PASS` for Knowledge Quality, the same knowledge digest `0c325cbdae1d65c6cc54f69bb229750850deb3eb2bf0e6da615d0e0d6c09eefb` and report digest `446f09e16c584d3610ad573feb5b008834ab809c066d1080d9395c253f551293` (26 fragments, three topics). The baseline's latest accepted receipt remains [`gh-49374686652-1`](../data/receipts/gh-49374686652-1.json); Continuity verified existing state, not a fresh knowledge acceptance. This entry neither reclassifies older observations nor records a new Bio QA execution, institutional registration or scientific result. No native workflow was dispatched and no workflow definition, registry or accepted data changed


### December 22 — scheduled receipt and bounded artifact replay

Readback at 2026-12-22T10:54Z UTC (18:54 Shanghai), pinned [main `7a84b3f`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/7a84b3f48644a6be4f7efa15b90ca14c759c1092), tree `8f6e91bffd7ed785ec4bc9166e14d6dc3945e1ee`. The date-filtered scheduled list returned one December 22 Run: [Daily 51005253135](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51005253135), attempt 1, created 07:56:58Z / 15:56:58 Shanghai, success. [Institutional Job 157467801795](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51005253135/job/157467801795) and [project Job 157467802370](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51005253135/job/157467802370) both succeeded. Continuity was due but `NOT_OBSERVED_AT_CUTOFF`; Knowledge and Bio were not due on Tuesday. Neither missing nor delayed receipt establishes a schedule failure or queue latency.

Recovered the two original ZIPs: [institutional-defaults 17524831465](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51005253135/artifacts/17524831465) (910 bytes, SHA-256 `d320df5b1488f6ab9002cd051b058ea7325783fa7cf272d73e21fd44c15f9aeb`) and [project-custom 17523434238](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51005253135/artifacts/17523434238) (15,997 bytes, SHA-256 `be41a489ac3f50b8d979cc902e6567d0a9dad62760964a50c2a75c0ad51a2fc1`). Both independently calculated ZIP digests matched provider metadata and ZIP integrity checks succeeded. The institutional report retains six public probes (one redirect, five HTTP responses, zero inconclusive); this is not institutional acceptance. The project report binds the base SHA and Run/Attempt 51005253135/1, with 11/11 checks passing and 63 file checks with no errors; the nested interoperability verdict remains `REVIEW_REQUIRED`, not an external registration failure.

The recovered Knowledge Quality report’s `knowledge_digest` of `005d9efce8ed47e9cf8c018fdb2ab754ab25db7c7cf312d34496614a0ac25208` matches the read-back accepted Knowledge state (26 fragments, three topics); the latest accepted event remains `gh-50784269823-1` (11 accepted events, logical December 21), `APPLIED / DOCUMENT_TEXT_UNCHANGED`. This is a receipt and artifact replay, not a new Knowledge acceptance, external service certification or a new research lesson. No production workflow was dispatched; no accepted `data/` was changed.


### December 23 review — late December 22 Continuity and current Daily evidence

**PIN / QUALIFY.** At 2026-12-23T07:52Z UTC (15:52 Shanghai), the review baseline was [main `072583a2d7886108c6938613323b23b9ef146ed4`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/072583a2d7886108c6938613323b23b9ef146ed4), tree `74f668714d4a4997ee333b45e0bc33aa1423ee0a`. The previous December 22 cutoff remains unchanged: its Continuity Run had not yet been observed. A later native [Continuity Run 51049112136](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51049112136), event schedule, attempt 1, was created 2026-12-22T11:45:13Z (19:45:13 Shanghai) at this newer main, with [Job 157616410176](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51049112136/job/157616410176) and nine listed steps successful. Record this as a later December 22 receipt, not a December 23 Continuity invocation or proof of measured scheduler queue time.

**EXECUTE / EVALUATE.** The [December 23 Shanghai creation-window scheduled census](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&created=2026-12-22T16%3A00%3A00Z..2026-12-23T08%3A00%3A00Z&per_page=100) returned one visible Run at the review cutoff: [Daily 51279995722](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51279995722), attempt 1, created 07:50:32Z / 15:50:32 Shanghai, success at the same head. Both [project Job 158405058913](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51279995722/job/158405058913) and [institutional Job 158405059365](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51279995722/job/158405059365) succeeded across their 16 listed steps. Continuity was due but `NOT_OBSERVED_AT_CUTOFF`; Knowledge and Bio were not due on Wednesday.

**AUDIT.** Independently retrieved three original ZIPs; their SHA-256 values below match provider metadata, and all archive member CRC checks passed.

| Observed archive | Bytes | SHA-256 |
| --- | ---: | --- |
| [Dec 22 Continuity 17542212793](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51049112136/artifacts/17542212793) | 965 | `309590ce366ca54544c2850308f719e7b11c033a33b22e0735398cf0a120cdcf` |
| [Dec 23 institutional 17639228139](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51279995722/artifacts/17639228139) | 937 | `2fee662a79ab6dfabe902244cc394cb7787c44847a3c9414bdcee06cb0e3cef3` |
| [Dec 23 project 17638988689](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51279995722/artifacts/17638988689) | 16,063 | `343a51e317c2daa05c9718624fd1789c336622500f50b9b195c20dd3db1af857` |

The current project report explicitly binds tested SHA and execution `51279995722-1`, with 11/11 passing checks (ten blocking, one advisory), 63 file checks with zero errors and 119 scanned documents with zero issues. Its nested external preflight remains `REVIEW_REQUIRED / MAIN_WORKFLOW_PORTABILITY_NOT_VERIFIED`, not an external registration failure. At 07:51:05Z the independent institutional report recorded WorkflowHub HTTP 200; LifeMonitor, OpenEBench, FAIRDOMHub and bio.tools HTTP 206; LS Login `INCONCLUSIVE_NETWORK` (`URLError`, no HTTP status). The latter differs from the preceding Daily report's six responsive probes; classify this endpoint read as inconclusive rather than a confirmed service outage or rejected institutional identity.

**REVIEW / REPLAY.** The two recovered Knowledge Quality JSON members (Dec 22 Continuity, Dec 23 Daily) are byte-identical and match a separate local structural-only CLI audit of the pinned main's current Knowledge bytes: 2,806 bytes, SHA-256 `6eabab18e5837a014d2ec7903e7c475892663b865c49f95321ce873f8a43c6b4`. The embedded report digest `9ffdc16ffa136b012f65a8d0eafcf66e63d3e06d293f8ca49ca433a320fabf51` independently recomputes after excluding the digest field; increasing the fragment count by one rejects the original digest. Both reports retain 26 fragments, three topics, nine review candidates, `NO_HUMAN_LABELS` and null precision/recall. The accepted-state and graph verifiers confirm 11 events, 17 entities and 26 relations. The accepted `data/` bytes are unchanged since [the December 21 native commit](https://github.com/lostlight530/life-science-ecosystem-lab/commit/f8f61178b101a7f667974762d736a4e0d2daff1e), with latest receipt `gh-50784269823-1`; neither later receipt is a new production acceptance.

中文：保留 22 日原截点，补记当晚真实 Continuity；23 日 Daily 双 Job 与原始 ZIP 独立核对，LS Login 的网络不确定性单独保留，三份相同质量报告仍不代表三次科研发现或科学验证。无新增生产接受、无调度变更、无重复历史归档


#### December 23 later Continuity readback

At approximately `2026-12-23T13:01Z` UTC (21:01 Shanghai), a later read of [the December 23 scheduled census through 13:00Z](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&created=2026-12-22T16%3A00%3A00Z..2026-12-23T13%3A00%3A00Z&per_page=100) returned two visible scheduled Runs, the previously recorded Daily and [Continuity 51322675430](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51322675430), event schedule, attempt 1, created `2026-12-23T11:37:22Z` / 19:37:22 Shanghai at [main `0e62516301240e46f379f272802e5fb174d34f39`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/0e62516301240e46f379f272802e5fb174d34f39), tree `afd42f2a0e22f85d1e08d5832873d4980e04b884`. [Job 158549574868](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51322675430/job/158549574868) succeeded across its nine listed steps. This supplements the earlier `NOT_OBSERVED_AT_CUTOFF` rather than overwriting that observation; creation time does not establish scheduler queue latency.

A separate review retrieved the original [continuity ZIP 17656949411](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51322675430/artifacts/17656949411) in memory (965 bytes, computed SHA-256 `706105f62cc770f680d5ded38ff28bcefb4d817e4c89a69b83fe2a6002d81dac` matched provider metadata; ZIP CRC passed). Its sole `knowledge-quality.json` member matches the preceding reports and this review's fresh local structural CLI replay (2,806 bytes, SHA-256 `6eabab18e5837a014d2ec7903e7c475892663b865c49f95321ce873f8a43c6b4`). The embedded report digest recomputed, and incrementing `fragment_count` by one rejected the original digest. The current Knowledge canonical digest and graph manifest agree with this report; all 34 `data/` paths and Blob identities match the December 21 native acceptance, and all 11 event-chain hashes verify through `gh-50784269823-1`, `APPLIED / DOCUMENT_TEXT_UNCHANGED`. The report remains structural PASS, 26 fragments, three topics, nine review candidates and `NO_HUMAN_LABELS`; no new acceptance, scientific result or external certification follows.

中文：23 日晚间原生 Continuity 已取得真实运行与原始 ZIP，保留此前截止点并追加当前状态核对；未新增生产接受、科研发现、经验分类或调度变更

### December 24 — bounded scheduled visibility checkpoint

At approximately 2026-12-24T04:56:30Z (12:56:30 Shanghai), independently re-read [main `a9b95c7eda19aece42254ff403db7de5970a65e3`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/a9b95c7eda19aece42254ff403db7de5970a65e3), tree `7fac98b9b4f66f87b7c9651bb6b8ae86aaa1ac1d`. The [bounded Shanghai creation-window census](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&created=2026-12-23T16%3A00%3A00Z..2026-12-24T04%3A56%3A30Z&per_page=100) returned zero visible Run IDs. Daily (09:41 Shanghai) and Continuity (12:17 Shanghai) were due but `NOT_OBSERVED_AT_CUTOFF`; Thursday is not the configured weekly Knowledge or Bio QA day. This is a provider-visible creation-window observation, not a failed or missing execution receipt, a dispatch-latency measure, or day closure.

The two-page currently visible scheduled census returned 152 unique successful Run IDs, 66 Daily, 67 Continuity, 10 Knowledge and 9 Bio QA, with latest visible Daily [51279995722](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51279995722) and Continuity [51322675430](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51322675430) already recorded above. This denominator does not include unavailable historical receipts or unobserved occurrences. No new native artifact was obtained or replayed for this date. Comparing the complete pinned tree with its parent `ab25c60aec3d0cdfd43c26cc43ea99e154a61512` confirms all 34 formal data Blob identities unchanged; latest accepted receipt remains `gh-50784269823-1`. No replacement workflow was dispatched or production data written. A later receipt, if observed, belongs to a separate dated readback.

中文：24 日本次核验截点两项日度调度均到期但尚不可见，保留实际观测，不推断漏跑、失败、根因或新增生产接受；后续真实回执另行追加，不改写本截点


#### December 24 later Daily and Continuity readback

At 2026-12-24T14:21Z UTC (22:21 Shanghai), re-read the two native scheduled Runs on pinned [main `41802ef1d3f0dde699c59e1edeaa9f73f2dc6ac7`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/41802ef1d3f0dde699c59e1edeaa9f73f2dc6ac7). [Daily 51539891037](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51539891037), event schedule, attempt 1 as bound by the recovered execution report, succeeded: [project Job 159286004089](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51539891037/job/159286004089) and [institutional Job 159286004620](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51539891037/job/159286004620), all 16 listed steps successful. Project execution report observed_at 07:52:43Z and institutional report observed_at 07:53:03Z. [Continuity 51577343291](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51577343291), event schedule, succeeded in [Job 159410527652](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51577343291/job/159410527652), all nine listed steps successful; job logs began 11:40:22Z and logged Knowledge Quality PASS at 11:40:24Z. All three job checkout logs confirm the pinned main SHA. Continuity attempt number was not independently collected. Job/report times are not Run creation clocks or queue measurements. The earlier 04:56:30Z observation remains `NOT_OBSERVED_AT_CUTOFF`; no native dispatch by the reviewer.

**AUDIT / REPLAY.** All three original ZIPs were downloaded, recomputed SHA-256 matched both artifact metadata and upload logs, and CRC checks passed:

| Observed archive | Bytes | SHA-256 |
| --- | ---: | --- |
| [Institutional 17748968614](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51539891037/artifacts/17748968614) | 945 | `206674a45ee9d1d4f56eaaeb54bcf7dfe3093a872f2703096158525165b75396` |
| [Project 17748462590](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51539891037/artifacts/17748462590) | 16,308 | `3b2737800e5e2e9414cf3d12f37a98d2e3fe79f746fcd133b88010e3e30a45da` |
| [Continuity 17764257459](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51577343291/artifacts/17764257459) | 965 | `28146569dcaa08a57d13b75c19ef69785780bf57d0e130c9b879290cc0023f46` |

The project report binds execution `51539891037-1` and tested SHA, 11/11 checks PASS (10 blocking, one advisory), 63 file checks and 119 documents scanned, zero errors/issues. Its nested ecosystem report remains `REVIEW_REQUIRED / MAIN_WORKFLOW_PORTABILITY_NOT_VERIFIED`. The institutional report records WorkflowHub HTTP 200; LifeMonitor and OpenEBench HTTP 206; FAIRDOMHub HTTP 503; bio.tools HTTP 521; LS Login `INCONCLUSIVE_NETWORK` (`URLError`, no HTTP status). These are six bounded public probe observations, not service-wide outages, registration refusals or scientific acceptance.

The two recovered Knowledge Quality JSON members are byte-identical (2,806 bytes, SHA-256 `6eabab18e5837a014d2ec7903e7c475892663b865c49f95321ce873f8a43c6b4`). Canonical sorted compact UTF-8 JSON excluding `report_sha256` recomputes `9ffdc16ffa136b012f65a8d0eafcf66e63d3e06d293f8ca49ca433a320fabf51`; incrementing the fragment count rejects the original digest. The report remains structural PASS, 26 fragments, three topics, nine review candidates, `NO_HUMAN_LABELS`, null precision/recall. Continuity logs report 17 entities, 26 relations, 11 events and the same knowledge digest `005d9efce8ed47e9cf8c018fdb2ab754ab25db7c7cf312d34496614a0ac25208`; latest accepted receipt remains `gh-50784269823-1` on the unchanged pinned main. This is the readback of existing state and original artifacts, not a new production acceptance or an independent scientific validation. No source registry, production data or native schedule changed.

中文：24 日晚间补记两项实际成功的原生 Run，三份原始 ZIP 的摘要、CRC、内部报告及负面对照已复算，保留上午截点、机构访问异常与嵌套复核状态，不把网络响应解释为全站故障，不产生新科研经验、生产接受或归档重复项

### December 25 — bounded creation-window review and prior metadata completion

At `2026-12-25T02:46:16Z` (10:46:16 Shanghai), with main [`ca454e71a22e65a9078dfb82a6d72ae6658d2404`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/ca454e71a22e65a9078dfb82a6d72ae6658d2404), tree `0b186c443f93b1f0439fb471f61f9d32c41b903e`, the [Shanghai creation-window scheduled census](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&created=2026-12-24T16%3A00%3A00Z..2026-12-25T02%3A46%3A16Z&per_page=100) returned zero visible runs via the GitHub connector. Friday's Daily (09:41) and Bio QA (10:19) nominal schedule times had elapsed, so both are `NOT_OBSERVED_AT_CUTOFF`; Continuity (12:17) was not yet due, Knowledge not scheduled for Friday. Direct anonymous API requests encountered timeout or HTTP 403; no negative institutional or provider-wide conclusion follows. This is not a failed or missing execution receipt, measured dispatch delay, replacement workflow or closed-day report.

A subsequent connector read of the already archived December 24 [Daily Run 51539891037](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51539891037) and [Continuity Run 51577343291](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51577343291) completes the previous metadata gap: both attempt 1, success, at head `41802ef1d3f0dde699c59e1edeaa9f73f2dc6ac7`. The Run creation clocks are 07:52:26Z and 11:40:13Z on December 24, distinct from the Job and report times already recorded. The historical cutoff and verified ZIP digests above are unchanged; no artifact was newly downloaded in this review. All 34 tracked `data/` paths and Blob identities agree with December 21 native acceptance `f8f6117`; the local strict state and graph verification retain 11 events, 17 entities and 26 relations at receipt `gh-50784269823-1`. No native dispatch, new production acceptance or scientific conclusion.

中文：25 日早间 Daily 与周五 Bio QA 到期但尚无可见运行，Continuity 未到期，补充 24 日原生 Run 的真实创建时间及 Continuity Attempt，保留前次原始 ZIP 证据并不冒充本次下载；不推断调度失败或新增生产接受

#### December 25 later Daily readback

A separate [Shanghai creation-window census](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&created=2026-12-24T16%3A00%3A00Z..2026-12-25T08%3A29%3A49Z&per_page=100), observed at 2026-12-25T08:29:49Z (16:29:49 Shanghai), returned one scheduled Run: [Daily 51752434201](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51752434201), attempt 1, success, created/started 08:06:11Z and updated 08:06:30Z. The tested [main `51c9cb6c876cd7be346ae50ea4609bb05c6f18ee`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/51c9cb6c876cd7be346ae50ea4609bb05c6f18ee), tree `c98a96a811073df8d496748885224008105568a9`, matches both checkout logs. [Project Job 159988195964](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51752434201/job/159988195964) and [institutional Job 159988196309](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51752434201/job/159988196309) succeeded with all 16 listed steps successful. Both reports observed_at 08:06:26Z. The earlier morning cutoff remains unchanged. Friday Bio QA and Continuity were due but `NOT_OBSERVED_AT_CUTOFF`; Knowledge remained not scheduled. A creation-window observation does not establish dispatch failure, cause, queue duration or whole-day completeness.

**AUDIT / REPLAY.** Both original ZIP archives were retrieved into an isolated analysis process and independently checked: actual byte size, SHA-256 and CRC agreed with provider metadata and upload logs (no additional production writes or archive publication).

| Observed archive | Bytes | SHA-256 |
| --- | ---: | --- |
| [Project 17834838497](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51752434201/artifacts/17834838497) | 16,458 | `2318d38a706b126987b9a1890270240c0c81a07d552732c81b3243a267a9500d` |
| [Institutional 17834733199](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51752434201/artifacts/17834733199) | 908 | `a61d28e0c82f5de041f1d3d9d25c114ed74bb28a171964455034ee18b5971517` |

Project execution `51752434201-1` binds the scheduled Run and tested SHA, with 11/11 checks PASS (10 blocking, one advisory), 63 file checks and 119 documents scanned, zero errors/issues. Nested ecosystem preflight remains `REVIEW_REQUIRED` with WorkflowHub local packaging review, LifeMonitor enrollment unverified and bio.tools curation required, not external acceptance. Six public institutional probe observations: LS Login 301 redirect; WorkflowHub and FAIRDOMHub 503; LifeMonitor, OpenEBench and bio.tools 206; zero inconclusive results. HTTP observations do not certify institutional availability, registration or delegated authority.

The recovered Knowledge Quality member is 2,806 bytes, SHA-256 `6eabab18e5837a014d2ec7903e7c475892663b865c49f95321ce873f8a43c6b4`, byte-identical in digest to the December 24 member above. Canonical compact sorted UTF-8 JSON excluding `report_sha256` independently recomputes `9ffdc16ffa136b012f65a8d0eafcf66e63d3e06d293f8ca49ca433a320fabf51`; incrementing the fragment count rejects the stored digest. The report is structural PASS with 26 fragments, three topics, nine review candidates, no structural findings and `NO_HUMAN_LABELS` (null precision/recall). All 34 tracked `data/` Blob identities agree with the December 21 native acceptance revision [`f8f61178b101a7f667974762d736a4e0d2daff1e`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/f8f61178b101a7f667974762d736a4e0d2daff1e). The later observation supplies a real new scheduled execution, not a newly accepted state or scientific conclusion.

中文：25 日下午补获原生 Daily 一次成功运行，两个原始 ZIP 摘要与 CRC 复核一致，项目 11 项检查通过但保留嵌套外部复核状态，机构 HTTP 响应仅为实际时点观测；Bio QA 与 Continuity 截点仍不可见，不改写早间证据、不推断漏跑、不新增生产接受


## December 26 · Retrospective December 25 Bio QA and Continuity receipt reconciliation

Observation and replay are separate from the native executions. The earlier December 25 cutoff above remains unchanged. Read-only replay was performed on December 26 at approximately 07:30–07:33 Asia/Shanghai (December 25 23:30–23:33 UTC); native Run metadata, Job arrays, artifact metadata and accepted-tree identity were re-read at December 26 01:19 UTC (09:19 Asia/Shanghai). The basis is [main 04596c3](https://github.com/lostlight530/life-science-ecosystem-lab/commit/04596c33d49ff2bbc2f3118e560d2430a60a25e5), recursive Tree `2e2e2c55dd81ea5cc8f0a267806acb6efbdecf6d`. All 34 tracked accepted `data/` Blob identities match the December 21 native acceptance revision above. Neither observation launches a workflow or writes native accepted state.

| Native scheduled Run, attempt 1 | Actual UTC creation → completion | Jobs and outcome |
| --- | --- | --- |
| [Bio QA 51759483070](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51759483070) | 2026-12-25 09:00:57 → 09:01:50 UTC | pinned-field 160011061800 (8 steps) and offline 160011062208 (10 steps), success |
| [Continuity 51779035387](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51779035387) | 2026-12-25 11:37:48 → 11:38:04 UTC | verify 160073876559 (9 steps), success |

Both Runs used the fixed main above. All 27 steps succeeded in the earlier replay. Artifact bytes were independently recovered during the 07:30–07:33 read-only review, with ZIP CRC and SHA-256 matching the upload receipts; the following metadata was separately re-read at 09:19. No raw ZIP or session details are committed.

| Artifact ID and name | Archive bytes | SHA-256 |
| --- | ---: | --- |
| 17838246951 / life-science-bio-offline-audit | 1298 | `edb21a746e5e474fd575aee3f5c8d60424dcf125e0914facb3156189906246f3` |
| 17837572976 / life-science-bio-pinned-field | 1356 | `642bb80e2486cb5ca4fa91add0d50a813729a5a65eaf1206f5c408a5ec577d48` |
| 17846041562 / accepted-knowledge-continuity | 965 | `61602694926e6be3569dec9da4638a0f905f2e9900e7e5f54613d899ab9be849` |

Bio native execution reported 359 tests and six successful pinned sources: CASP15 pair 117/117 Cα, OpenFold FASTA/PDB 191/191, ProteinGym FASTA/PDB 161/161. Offline CWL FASTA contained two records, 24 residues and two uncertain residues (WARN); offline PDB contained one chain and two Cα (PASS). In the separate December 26 morning replay, six fixed source byte streams (551,564 bytes) matched Git Blob identity, manifest length and report SHA-256; six independently calculated counts and three pairwise sequence digests agreed, and six first-byte mutation controls were rejected. These are file-level checks, not protein fold or biological accuracy judgements.

Continuity retained the 2,806-byte Knowledge Quality member with SHA-256 `6eabab18e5837a014d2ec7903e7c475892663b865c49f95321ce873f8a43c6b4`, canonical report digest `9ffdc16ffa136b012f65a8d0eafcf66e63d3e06d293f8ca49ca433a320fabf51`, 26 fragments, three topics, nine review candidates and NO_HUMAN_LABELS (precision/recall null). The earlier independent replay checked canonical report digest, 17 entities, 26 relationships and the 11-event chain, with rejected fragment-count, missing graph row and changed event-date controls. Raw JSONL bytes and canonical array digests are distinct comparators; an initial comparator mismatch in the replay was corrected and was not evidence of a native failure. No new accepted state or scientific conclusion is inferred.

The 09:19 Asia/Shanghai native schedule observation precedes the daily 09:41 and continuity 12:17 nominal cron times for December 26; no December 26 scheduled runs were visible at this cutoff. This is NOT_DUE, not a missed run determination. December 25 has three distinct visible scheduled runs (Daily plus these Bio QA and Continuity executions), not three additional runs beyond the previous Daily observation. No source admission, production mutation, release, institutional certification or external adoption is implied.

中文：26 日回放补齐 25 日原生 Bio QA 与 Continuity 迟到回执；原截止点、原始失败与未知记录保持不动，三份 ZIP 独立保管核验与后来元数据复读分开，六项固定输入和六项扰动检查只验证文件级证据，未知科研结论仍保留；26 日两项日度调度在本次截点尚未到预定时间，不额外启动，不改变生产状态


### December 26 · later scheduled-run visibility checkpoint

The December 26 read-only [visible Run census](provenance/README.md#december-26--year-end-github-governance-baseline-open-december-and-w52) re-read the current main and the entire currently visible parent population. Both 09:41 Daily and 12:17 Continuity nominal Asia/Shanghai times had passed; no December 26 scheduled Daily or Continuity was visible at this later cutoff. Status is `NOT_OBSERVED_AT_CUTOFF`, not a proved missed schedule. The earlier 09:19 observation remains `NOT_DUE` at its own cutoff. The December 26 push-triggered self-check is distinct from a schedule event. No substitute dispatch or production write.

中文：本次后续回读不覆盖上午的未到期状态，当前定时 Run 未观测不表示失败或平台故障；保留实际调度、观察截点和未来纠正关系

### Subsequent December 26 cutoff — 14:57 Asia/Shanghai

The fresh paginated Run census retains the same 157 visible scheduled Runs.
December 26 Daily and Continuity schedules still returned no new visible Run
at 06:57 UTC; latest visible scheduled Daily and Continuity remain December 25
Run 51752434201 and 51779035387 respectively. All 33 added visible Runs since
the earlier December 26 census were push or PR events. This is a bounded
NOT_OBSERVED_AT_CUTOFF, not a missed-schedule or failure claim, and no duplicate
dispatch was made. See the [dated follow-up](provenance/README.md#december-26--protein-and-lipid-development-and-governance-alignment).


### December 27 · retrospective December 26 late scheduled receipts

At the December 27 Asia/Shanghai cold start (December 26 16:12–16:16 UTC), the preceding December 26 14:57 `NOT_OBSERVED_AT_CUTOFF` observation remains valid at its own cutoff. The [observed main](https://github.com/lostlight530/life-science-ecosystem-lab/commit/1a61cb5be67bee61d04b3379225f3d07d309f4c5) has Tree `23a58e8f91069f708424276bfe8c1bbf9d6c7a83`. All 34 accepted `data/` Blob identities are unchanged against both the previously observed `f5c1540` and the December 25 accepted-tree comparison `2e2e2c55dd81ea5cc8f0a267806acb6efbdecf6d`.

| Native Run (attempt 1; schedule) | Created UTC / Shanghai | Observed Job and Step receipts |
| --- | --- | --- |
| [Daily 51917711032](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51917711032) | 2026-12-26 07:49:09Z / 15:49:09 | [Institutional defaults Job 160517406984](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51917711032/job/160517406984) and [Project custom Job 160517407153](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51917711032/job/160517407153), both success; all 16 listed Steps success |
| [Continuity 51938556521](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51938556521) | 2026-12-26 11:04:10Z / 19:04:10 | [verify Job 160583608845](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51938556521/job/160583608845), all 9 listed Steps success |

The actual Daily logs report five institutional unit tests and `PUBLIC_HTTP_READ_ONLY`; all eleven bounded custom checks return `PASS 0`. Continuity logs record 17 entities, 26 relations and 11 events, with knowledge provenance and content verified and `KNOWLEDGE_QUALITY_PASS`. Both native Runs tested the exact observed main. The read-only observation does not imply an official institution approval, new scientific finding or new production acceptance.

| Visible Artifact | Provider ZIP size | Provider ZIP digest |
| --- | ---: | --- |
| institutional-defaults 17900441524 | 910 bytes | `sha256:7b8b8434adeb88f8ee8c46f5f40080deae3b84040520f03480c3fff760295418` |
| project-custom 17900276908 | 17824 bytes | `sha256:05b43c7a69e90d7b9584384ba0bcda549f29ff738e4456cfb4b2abaacfb87adc` |
| accepted-knowledge-continuity 17908600656 | 965 bytes | `sha256:d61469813e4471e5bdc1f2dc12ded0d60dd8d7f773d3b136219e765f0a7e114f` |

These are independently read provider-reported Artifact metadata and Job logs, **not** newly downloaded or independently replayed ZIP bytes. Preserve prior archive byte evidence separately. December 27 Daily and Continuity nominal times (09:41 and 12:17 Shanghai) have not yet arrived, Knowledge (Monday) and Bio QA (Friday) are not scheduled for Sunday. December 27 is `NOT_DUE`, not a missed run or a claim of whole-day closure. No substitute dispatch or production write.

中文：27 日凌晨补记 26 日两个迟到原生定时回执，保留前次截止点；实际 Job、Step 和日志通过，ZIP 字节未独立恢复；27 日本日尚未到调度时间，不额外启动，无新生产接受；机构公共只读观测不是审批或认证


### December 27 · native Daily receipt and open Continuity cutoff

**Observation:** December 27, approximately 09:02–09:05 UTC (17:02–17:05 Asia/Shanghai), read-only against [main `808c50b9530f6ed7663a4d9f460ae16cf90aa18c`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/808c50b9530f6ed7663a4d9f460ae16cf90aa18c), recursive Tree `b0b9bde5e9a08c80d94019b2943660058ab83fe7`. The earlier December 27 cold-start NOT_DUE status remains valid at its own observation cutoff.

The scheduled [Daily Run 52077007200](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52077007200) was created 2026-12-27T07:46:23Z (15:46:23 Shanghai), attempt 1, head `808c50b9530f6ed7663a4d9f460ae16cf90aa18c`, completed success. Creation time is an observed timestamp, not a measured scheduler queue duration. The two native Job and log receipts are distinct:

| Native Job | Actual start → completion UTC | Result |
|---|---|---|
| [Institutional defaults 161024618825](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52077007200/job/161024618825) | 07:46:31 → 07:46:42 | eight listed Steps success; five institutional unit tests; `PUBLIC_HTTP_READ_ONLY` |
| [Project custom 161024619058](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52077007200/job/161024619058) | 07:46:30 → 07:46:40 | eight listed Steps success; all eleven bounded custom checks return `PASS 0` |

The actual custom log lists manifest, regression, documentation, metadata, RO-Crate, publication boundary, accepted state, Knowledge, graph, Knowledge quality and ecosystem preflight. The source and institutional planes retain separate authority; these checks do not establish institutional approval, biological validity or new scientific findings.

| Artifact metadata ID | Name | Bytes | Provider SHA-256 |
|---:|---|---:|---|
| 17963350768 | project-custom | 17989 | `57e0017833294ba4af7450e134ee522690d4b2d9cac77c58b5a99a36008880ae` |
| 17963210867 | institutional-defaults | 910 | `584cac7fd5761f55aac805e2e75130ddd10d4f24a38f230c8f4e6a3243036701` |

Both metadata records bind the same native Run/head, are not marked expired, and their IDs and sizes match the actual upload logs. The provider download operation returned archive references, but the local workspace could not materialize the ZIP bytes; no independent ZIP digest or member replay follows. Preserve prior byte-replay claims separately.

All 34 accepted `data/` Blob identities match the December 21 native acceptance revision `f8f61178b101a7f667974762d736a4e0d2daff1e`; the current ledger and graph still contain 11 events, 17 entities and 26 relations, with latest receipt `gh-50784269823-1`, `APPLIED / DOCUMENT_TEXT_UNCHANGED`. The December 27 Continuity nominal time (12:17 Shanghai) has passed, but the schedule-filtered readback at this cutoff shows no December 27 Continuity Run: `NOT_OBSERVED_AT_CUTOFF`, not proved missed delivery. Knowledge (Monday) and Bio QA (Friday) remain `NOT_DUE` for Sunday. No substitute dispatch or production write; December 27 is not a whole-day closure.

### December 27 · late Continuity receipt

**Observation:** December 27 approximately 12:46–12:48 UTC (20:46–20:48 Asia/Shanghai), against [main `b58c8d4df4a1107088faa01d20806c4aad5c9624`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/b58c8d4df4a1107088faa01d20806c4aad5c9624), Tree `1300489bdf074eb2abf8ca4853acceae732bb900`. The earlier `NOT_OBSERVED_AT_CUTOFF` Continuity observation remains valid at its own cutoff; a later actual Run is now visible.

Scheduled [Continuity Run 52100110536](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52100110536) was created 2026-12-27T11:14:39Z (19:14:39 Shanghai), attempt 1, at this exact head. The [verify Job 161098817755](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52100110536/job/161098817755) started 11:14:45Z and completed 11:14:51Z, with all nine listed Steps successful. The Job log records `state verify --require-accepted` yielding 11 events, 17 entities, 26 relations and knowledge digest `005d9efce8ed47e9cf8c018fdb2ab754ab25db7c7cf312d34496614a0ac25208`, followed by `KNOWLEDGE_QUALITY_PASS`. This is read-only verification of existing accepted state, not a new production receipt.

Artifact metadata ID `17971713315`, `accepted-knowledge-continuity`, 965 bytes, provider SHA-256 `3d50f0e7aaa687d3bae5c0222aac6ffe2ca84c0401ee75d14d7f8b1227a88db0`, not expired, binds the same Run/head; the Job log matches the uploaded size and ID. No ZIP bytes were collected or independently replayed in this observation. All 34 accepted `data/` Blob identities continue to match `f8f61178b101a7f667974762d736a4e0d2daff1e`. Daily and Continuity have visible successful native receipts for December 27; Knowledge and Bio QA remain `NOT_DUE` on Sunday. Do not infer exact queue delay, whole-day closure, registry acceptance or scientific validity; no substitute dispatch or production write.

中文：27 日晚间读回本日真实 Continuity 回执，保留前次不可见截面；实际 Job、Step 与日志一致，原始 ZIP 未取得，不提升科学或生产接受状态

## December 28 · native Daily, Knowledge and late Continuity receipts

**Observation:** December 28, approximately 13:48–13:53 UTC (21:48–21:53 Asia/Shanghai), read-only on [main `6e8471c4aa25afb748eb9afe4a8ba0f63cd7f26f`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/6e8471c4aa25afb748eb9afe4a8ba0f63cd7f26f), Tree `f82faf9d192c1820074035ab491c5834c742ec76`. The [December 28 Shanghai creation-window scheduled census](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&created=2026-12-27T16%3A00%3A00Z..2026-12-28T15%3A59%3A59Z&per_page=100) returned three visible completed Run identities, all attempt 1, with five successful Jobs and 56 successful listed Steps, plus one conditional Knowledge failure-diagnostics Step skipped. The observation remains a partial calendar day and does not establish schedule causes or dispatch latency. Bio QA is not scheduled for Monday.

| Native schedule | Actual Run created (UTC / Shanghai) | Tested head | Latest-attempt Job IDs |
|---|---|---|---|
| [Daily 52260361949](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52260361949) | 08:51:28Z / 16:51:28 | `ec252e9a95e1ecb743402b86efa87292dce95315` | [institutional 161612451708](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52260361949/job/161612451708), [project 161612452235](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52260361949/job/161612452235) |
| [Knowledge 52288853245](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52288853245) | 11:50:06Z / 19:50:06 | `ec252e9a95e1ecb743402b86efa87292dce95315` | [validate 161707098344](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52288853245/job/161707098344), [apply 161707297788](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52288853245/job/161707297788) |
| [Continuity 52303707458](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52303707458) | 13:21:11Z / 21:21:11 | `6e8471c4aa25afb748eb9afe4a8ba0f63cd7f26f` | [verify 161756650443](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52303707458/job/161756650443) |

The two Daily Jobs independently returned `PUBLIC_HTTP_READ_ONLY` institutional observation and `PROJECT_CUSTOM_DAILY_EXECUTION PASS`; the project log lists eleven named checks PASS. No institutional certification is inferred. Knowledge validation logged `KNOWLEDGE_QUALITY_PASS` and `DOCUMENTATION_PASS`, then its guarded apply recorded `NO_MEANINGFUL_DELTA`, `WRITE_BOUNDARY_OK: 0 paths` and the unchanged validated world line. This is a successful actual native lifecycle execution without additional accepted production state or a replacement dispatch. Continuity independently read the current Git-accepted graph (11 events, 17 entities, 26 relations) and logged `KNOWLEDGE_QUALITY_PASS`.

All four visible Artifact IDs, byte counts and provider-reported SHA-256 digests agree with the corresponding actual Job upload logs; none reported expired at this readback. No newly downloaded ZIP bytes or independent artifact-body replay is asserted.

| Artifact ID / name | Provider ZIP bytes | Provider SHA-256 (also in Job upload log) |
|---|---:|---|
| `18034368800` institutional-defaults | 909 | `c63d4516f6e841e1c5d02a471d7b5b0477433b1ad650ca74e4977b1d12b1ebaa` |
| `18036050745` project-custom | 18155 | `d4794e6fa460e7b4c19ca55cce2c943a514d17df7dba599873d7610fc86e23b3` |
| `18047301760` life-science-verified-knowledge | 37784 | `6f361ec548b18e9b872143597e007108e5fbfa7b13cae375b5672d5e13857063` |
| `18054285557` accepted-knowledge-continuity | 965 | `19929aae9c694b21b5d8acb8e66e8cfb7d6ac12d7d68b4d2211ec205c49d7c35` |

The current main's 34 `data/` Blob identities independently match the December 21 acceptance revision `f8f61178b101a7f667974762d736a4e0d2daff1e` (Tree `8c6ff84b7dea775810d69299f459677026cfd65c`) with zero differences, retaining receipt `gh-50784269823-1`. The archived December 28 artifact census at [its frozen cutoff](../artifacts/README.md) remains unchanged: the later Knowledge and Continuity Runs do not extend that archive retroactively. No registry mutation, new source admission, scientific result or full-day closure is implied.

中文：28 日实际 Daily、Knowledge、Continuity 三次原生 schedule 均已取得 Run／Job／Step 与 Artifact 上传回执；Knowledge 实际无实质变化，写入边界零路径，当前正式数据三十四个 Blob 与历史接受基线逐一相同；晚到实测只登记本次真实回执，不覆盖已封存的产物归档，不推断完整自然日、调度原因或科学验收

## December 29 · completed native Daily and Continuity receipts

**Observation:** December 29 16:01–16:03 UTC (December 30 00:01–00:03 Asia/Shanghai), on [main `f7ff7c7ba017ccfdfa07f932c34922b969bcc4c8`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/f7ff7c7ba017ccfdfa07f932c34922b969bcc4c8), Tree `8b3755c2bac843f3c443dfa9cb5a248b19a9d81e`. The [December 29 Shanghai creation-window scheduled census](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/actions/runs?event=schedule&created=2026-12-28T16%3A00%3A00Z..2026-12-29T15%3A59%3A59Z&per_page=100) returned two completed schedule Runs, both attempt 1, three successful Jobs and 25 successful listed Steps, no failed or skipped Step. This is a later readback of the December 29 window, not December 30 execution.

| Native schedule | Actual Run created (UTC / Shanghai) | Tested head | Job identities |
|---|---|---|---|
| [Daily 52485090536](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52485090536) | 08:49:36Z / 16:49:36 | `f7ff7c7ba017ccfdfa07f932c34922b969bcc4c8` | [project 162368968190](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52485090536/job/162368968190), [institutional 162368968755](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52485090536/job/162368968755) |
| [Continuity 52523603548](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52523603548) | 12:46:15Z / 20:46:15 | `f7ff7c7ba017ccfdfa07f932c34922b969bcc4c8` | [verify 162498943877](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52523603548/job/162498943877) |

The institutional Job returned `PUBLIC_HTTP_READ_ONLY`; the project Job returned `PROJECT_CUSTOM_DAILY_EXECUTION PASS` with eleven named checks PASS (manifest, regression, documentation, metadata, rocrate, publication boundary, accepted state, knowledge, graph, knowledge quality, ecosystem preflight). Continuity read 11 events, 17 entities and 26 relations with knowledge digest `005d9efce8ed47e9cf8c018fdb2ab754ab25db7c7cf312d34496614a0ac25208` and returned `KNOWLEDGE_QUALITY_PASS`. Native upload logs agree with all three provider Artifact records:

| Artifact ID / name | Provider ZIP bytes | Provider SHA-256 (also in Job upload log) |
|---|---:|---|
| `18128777791` institutional-defaults | 910 | `4148487b8e915f77e390f02605f8d1cad8927908059099a6b594732cc9d3d2ba` |
| `18129476293` project-custom | 18315 | `3bf3836c09b33f8cdeed1efa14e89aed2dcee230678c889429404f36f94241c9` |
| `18145486539` accepted-knowledge-continuity | 965 | `40621390d4f983f21f3ecba9a43bd44b84756194a081f2061e00ade04b1b1910` |

All three were reported unexpired. ZIP bodies were not downloaded or independently hashed. A separate comparison of the two nontruncated Git trees found all 34 accepted `data/` Blob identities unchanged from the December 21 accepted baseline `f8f61178b101a7f667974762d736a4e0d2daff1e`. December 30 Shanghai-window scheduled Run count was zero at this early observation; no substitute dispatch, source admission, production effect, or scientific certification follows.

中文：12 月 29 日两项原生任务的实际 Run、Job、Step、日志与 Artifact 元数据分别核对，三十四个正式数据 Blob 与已接受基线一致；本次在 30 日凌晨回读昨日回执，不把昨日执行当作当天运行，不改原始归档、不宣称 ZIP 已复现或新增科学结论


## December 30 · two native scheduled receipts retained on December 31

**Observation:** 2026-12-30T16:25:33.965Z UTC (December 31 Asia/Shanghai), main [`f901e1ed1e7826fa9e746fd15ee37481e713d127`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/f901e1ed1e7826fa9e746fd15ee37481e713d127), Tree `50e68acd974ceac2b1ccad4ae7d999bbf20f64a0`. These two actual scheduled Runs were found by commit-scoped provider queries on the two respective source heads, not a complete time-window census; the anonymous whole-window request did not return a usable response.

| Native schedule | Tested head | Successful Jobs and listed Steps |
|---|---|---|
| [Daily 52713680015](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52713680015) | `5963756a2dd8486b3f467eb5dbbad0758048ced8` | project 163141886115 and institutional 163141886376; 16 Steps |
| [Continuity 52745209140](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52745209140) | `f901e1ed1e7826fa9e746fd15ee37481e713d127` | verify 163248128274; nine Steps |

The Daily logs on December 30 UTC record eleven checks `PASS 0` and `PROJECT_CUSTOM_DAILY_EXECUTION PASS` at 08:39:55Z; the institutional check returned `PUBLIC_HTTP_READ_ONLY` at 08:40:17Z. Continuity returned 11 events, 17 entities, 26 relations and knowledge digest `005d9efce8ed47e9cf8c018fdb2ab754ab25db7c7cf312d34496614a0ac25208`, followed by `KNOWLEDGE_QUALITY_PASS` at 11:58:45Z. These actual log times are not Run creation clocks or inferred scheduler delay.

| Visible Artifact ID / name | Provider ZIP bytes | Provider SHA-256, matched in upload logs |
|---|---:|---|
| 18223994340 institutional-defaults | 936 | `f3edc3e631ed0147c1db3f0ba6886e3e9afc9e4e54514410b63008dfe9777f22` |
| 18223794730 project-custom | 18389 | `1a7ebd5f180f00c85cfbd1bf0affa5dcdf1d12fda9d43ecd08f9f89a9824e093` |
| 18238536378 accepted-knowledge-continuity | 965 | `90b937b31ca3d54273d23e4f29bc9e5ec9dd0a72a2a5d61bb3ed61bbf83ebf57` |

All three metadata objects were reported unexpired; no ZIP was downloaded or independently rehashed. A Git tree comparison against the exact December 21 accepted commit `f8f61178b101a7f667974762d736a4e0d2daff1e` confirms all 34 accepted `data/` paths and blobs unchanged. December 31's nominal Daily 09:41 and Continuity 12:17 Shanghai have not arrived; Knowledge is Monday and Bio Tool Friday, so no substitute dispatch. December and W53 are still OPEN; no whole-month, annual, external scientific or production acceptance claim follows.

中文：本次为 31 日凌晨回读 30 日两项真实原生执行，不把其当作 31 日运行；三十四个正式数据 Blob 不变，Artifact 元数据与日志一致而 ZIP 未独立复验，未到期任务不触发


## December 31 · annual artifact reconciliation at the partial-day cutoff

The [2026 continuation](../artifacts/2026/README.md) retains all observed Run and Artifact identities from the original October 16 origin through the bounded December 31 capture, with independently recomputed UTC and Shanghai day/month buckets in its [calendar](../artifacts/2026/calendar.json). It now independently verifies the actual recovered ZIP identities for the December 29 and December 30 artifacts described above; those original metadata-only observations are retained unchanged.

At the annual checkpoint, both December 31 nominal Shanghai Daily (09:41) and Continuity (12:17) triggers had elapsed, but the bounded provider query returned no December 31 scheduled Run identity. This is an open visibility observation, not a final execution failure or an invitation to dispatch a substitute. The 27 visible Run creations are not additional scheduled tasks. December and W53 remain open; further evidence belongs to its actual date. No native acceptance or scientific conclusion follows from the artifact archive.

中文：原始日度记录和原先仅有元数据的回执保留，年度增量以实际下载字节补充；31日午间原生日程已到时，但尚无实际创建回执，不能提前结月、封年或重复触发


### December 31 · later directly recovered native Daily receipt

At the independently rechecked Shanghai December 31 cutoff (UTC 2026-12-31T08:37:31.501Z), GitHub returned one scheduled Run in the local-date window: [Daily 52932497449](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/52932497449), created at 08:35:43Z, completed success, on main [96cf96e63813ca72928f9f2f7add078d620c449a](https://github.com/lostlight530/life-science-ecosystem-lab/commit/96cf96e63813ca72928f9f2f7add078d620c449a), Tree `cee3cd9fb718e95e7c69004ab33243795c3949bd`. Both institutional (163878491842) and project (163878492291) Jobs and all 16 listed Steps succeeded. The provider creation time, not the nominal 09:41 Shanghai schedule, identifies this receipt.

The two [source-bound ZIPs](../artifacts/2026/README.md) match the provider sizes, digests and CRCs: project-custom 18316556519 (18,467 bytes, `f963419a4dccc0854a4791f1e914dd34b7722b386c113f65ff65b146adb7a8d5`) and institutional-defaults 18314744783 (937 bytes, `a7b906b258f937d1037d263485cfed57239c3f731b0b331a33bf9b89194ad539`). The project execution report observed at 08:35:59Z records 11 selected checks with exit code zero, status PASS, zero blocking and advisory failures. The institutional PUBLIC_HTTP_READ_ONLY report observed at 08:36:08Z records one inconclusive network result (LS Login), two HTTP 503 observations (WorkflowHub and FAIRDOMHub), and three HTTP 206 observations (LifeMonitor, OpenEBench and bio.tools). Job completion is not availability, registration, account access or scientific acceptance.

The Continuity 12:17 Shanghai nominal time had elapsed, but no distinct Continuity scheduled Run was visible in the bounded query. This is NOT_OBSERVED_AT_CUTOFF, not a confirmed failed or missed execution; no substitute dispatch. All 34 accepted `data/` paths and Git Blob identities match the December 21 accepted baseline. The visible December 31 pre-PR archive contains 37 Run IDs and 71 Artifact IDs, one scheduled Run, with original noon evidence retained.

中文：31日傍晚回读真实 Daily 定时运行及工作清单，项目检查 11 项全部退出零，机构公开可读检查保留一个网络不确定、两个 503 和三个 206；独立 Continuity 仍仅为截止点未观察到，不重复触发，不改变生产数据、不用工程成功替代科学结论
