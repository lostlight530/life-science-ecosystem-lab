# Research software maintenance and publication boundaries

[Documentation index](README.md) · [Verification results](VERIFYING_RESULTS.md)

## Repository maintenance

For a complete, frozen baseline of the repository's actual evolution, review [the origin-to-present audit](REPOSITORY_HISTORY_AND_PROVENANCE.md), [the initial three raw history snapshots and their independently dated additions](provenance/README.md) and [remaining falsification questions](CLAIM_VERIFICATION_GAPS.md). These files are dated historical observations, **not** accepted production data or a substitute for future remote cold starts. Normalize inconsistent names using the [complete source-pinned file, PR and commit taxonomy](taxonomy/README.md) and its [correction register](taxonomy/CORRECTION_REGISTER_2026-11-03.md), never by rewriting Git identities, archived observations or published permalinks. When new evidence arrives, append a separately dated source-backed observation instead of silently rewriting the historical snapshot or inferring scientific truth from CI activity.

- Pull requests: run code regression, offline CWL replay, graph JSONL reconstruction and Tool inspection tests before merging
- Periodic knowledge cycle: read only approved sources, verify source identities, build knowledge and graph projections, compare to active knowledge, accept verified meaningful changes only
- Independent Tool cycle: validate the installable CLI, test isolated third-party fixtures, audit local documentation and emit a reusable machine report
- Release review (as needed): distinguish repository source archives, installable distributions and frozen registry records; follow the [release preparation and identity review](#release-preparation-and-identity-review) below
- External integration: record registration/enrollment states as prepared, submitted, accepted or externally verified; never infer acceptance from CI
- Cross-platform byte contracts: keep root `.gitattributes`, fixture digests and Linux/Windows Framework checks aligned; a Linux-only green result is insufficient for exact-byte portability

## Human-readable / machine-readable surfaces

| Human readers | Machine consumers |
| --- | --- |
| `README.md`, `docs/`, `.github/INDEX.md`, `evidence/README.md` | `data/knowledge/*.jsonl`, JSON artifacts, RO-Crate, Bioschemas JSON-LD |
| Changes and reproducibility notes | Evidence JSON reports, receipts, SARIF and verified source identifiers |

The machine-readable external-state authority is `metadata/standards-status.json`. Human-readable summaries must not silently outrun it, and private dashboard observations must remain distinguishable from public registry verification

User-contributed research proposals, including those produced using third-party Agents, remain untrusted until independently reviewed. There is no obligatory Agent package, Skills collection, model key or hidden run dependency.

## Safe operations

Scheduled and explicitly authorized main-branch runs may write only to `data/`; PR jobs are read-only. Any source registry expansion, workflow code change or new external registry claim requires normal code review. Published artifacts must not contain tokens, hidden policies, private research notes, or internal decision histories. Git history cannot be erased merely by deleting a tracked file.

Required PR validation is contributor-neutral. Human contributors, Codex, Jules and external GitHub Apps submit through the same read-only contract jobs; maintainers must not add `github.actor` bypasses or blanket `continue-on-error`. External institutions and registries are observers rather than merge prerequisites, so their authentication, uptime and acceptance state must not be placed in required local CI

The four validation domains run independently and retain bounded diagnostics even when another domain fails. Their aggregate verdict represents the original four-domain engineering result, not human admission or server-enforced merge protection. This isolation does not weaken production authority: native apply still depends on successful native validation and retains its existing world-line and `data/` write boundary

The public repository documents **observable behavior** and how to reproduce it. It does not publish internal research planning, private collaboration strategies or unsupported claims. Do not include internal documents in Git, uploaded Actions artifacts, CI logs or PR descriptions.

## Native production operation

The native Knowledge Workflow is intentionally **manual/scheduled only**. Manual dispatch may select only a profile registered in `evidence/profiles/workflow-profiles.json`; an isolated profile remains read-only. A manual `native` run is authorized through GitHub Actions on `main` with `persist=true`; otherwise the dispatcher runs read-only. The schedule always resolves `native` and retains guarded acceptance. See [Production Operations](PRODUCTION_OPERATIONS.md) for separate evidence levels and the post-push remote-HEAD verification.

After collection, the read-only validation job passes an immutable source + knowledge Artifact to the write job. The write job verifies both the validated Git SHA and the current remote main world-line before applying, checks candidate/knowledge/graph/receipts, stages only `data/`, verifies the remote SHA again, and pushes. A **post-push** verification confirms the actual remote main ref equals the local accepted commit. Any failure is not accepted production.

Failed validation uploads **diagnostics and docs-audit reports only**, when available. No private inputs or raw upstream document text are added to that failure-report Artifact. Real public upstream source content may be included in accepted `data/` snapshots under the established provenance policy, subject to source copyright/license review.

## Execution and production checkpoints

- `candidate.run_id` / `receipt.snapshot_id`: content-derived snapshot identity, legitimately reused if upstream content is restored
- `receipt.execution_id`: unique execution attempt; GitHub runs use run ID and attempt ID, local invocations may provide their own bounded identifier
- `receipt.change_kind`: distinguishes first acceptance, profile changes, selected document changes and unchanged selected document text with revised provenance
- Before applying a new candidate, the lifecycle verifies the existing accepted state (including ledger and latest receipt linkage) and returns `EXISTING_STATE_INVALID_NO_APPLY` when it is damaged; it must not overwrite a broken baseline as though it were repaired
- Only canonical `YYYY-MM-DD` logical dates are valid for archive paths; candidate `run_id` must equal the digest-derived snapshot ID even if an attacker recomputes the JSON envelope digest
- After an accepted production operation, run `ls-knowledge state verify --repository-root . --require-accepted`. An empty bootstrap repository must not be described as accepted production state
- Before enabling writes, manually trigger a read-only workflow (`persist=false`) and examine diagnostics and `projection_eligible` from the artifact
- A public upstream source does not by itself authorize unrestricted republication. Before broadening inputs, review the source's license, data minimization and retention of copied text and artifacts

## Partial-observation gate

If an optional approved source fails at commit, tree, selected-document or blob retrieval, the collector discards that source's entire partial result and preserves an explicit diagnostic. Required sources missing all selected documents fail the collection rather than masquerading as an empty but successful observation. The native workflow explicitly writes the collector diagnostics and supplies them to aggregation. The aggregation CLI then marks a candidate with nonempty diagnostics ineligible for native knowledge persistence. A standalone collection/aggregation caller must preserve and pass these diagnostics explicitly: omitting them leaves the aggregation defaults and cannot establish complete source coverage. A transient missing source must not be silently converted into a document-deletion fact. The read-only artifacts remain inspectable for follow-up. Accepted graph snapshots and event chains are verified with repository state checks.

## Independent experimental component maintenance and merge authority

The independently installed Framework has its own tests and Linux/Windows checks; this does not make its results interchangeable with Knowledge Workflow, Evidence Tool or Bio Tool outputs. The dedicated [synthetic challenge](../framework/docs/CONTRACT_CHALLENGE.md) must be reproducible and retained as a candidate, not transformed into accepted biological knowledge

The independent Research Workflows package has its own read-only Linux/Windows CI and typed namespace policy. Its tests are separate from the original aggregate, and fixed-reference updates require an explicit source pin and replay. Current source inventories must include it without retroactive publication claims.

Cross-domain engineering changes should identify which interface version, input bytes, method declarations, error/abstention conditions and independent domain-specific checks were examined. Baselines and oracle expectations must be versioned and revisable. Negative outcomes and missed detections belong in the report, not in an ignored CI log

### Branch protection is a separate authority plane

As observed via the public GitHub branch metadata on 2026-10-25 and **rechecked on 2026-10-29** against `main` at `6c93ff269b18ba62cf186ea63baf53721fb2217a`, `main.protected=false` and the repository rulesets endpoint returned `[]`. The observation concerns the server-side policy read, not the CI implementation. Check current [branch metadata](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/branches/main) and [repository rulesets](https://api.github.com/repos/lostlight530/life-science-ecosystem-lab/rulesets) again before treating these values as current. This is a point-in-time repository-governance observation, **not** a property of any workflow or permission to bypass checks

The GitHub-native `validate` aggregate check fails when an internal domain fails, but that fact **alone does not prove** that GitHub's server will reject a direct push or PR merge. A maintainer with repository administration authority should separately enable and verify the intended branch protection/ruleset, including required status contexts, review policy and privileged bypass rules. At the 2026-12-02 observation of main `65d78185`, branch metadata again returned `protected=false` and rulesets `[]`. No server-side enforcement is inferred; this maintenance does not alter administrative settings. Do not mark that work completed from a passing Actions run

Any maintenance PR that changes source declarations, metadata or documentation should preserve the frozen `v0.4.0` release identity and distinguish the later experimental Framework and Research Workflows package versions `0.1.0`; never rewrite old registry records to include new software retroactively

## File and documentation debt

File/document debt is a demonstrated violation of the applicable repository convention by a file, document, path assignment or dependency: unnecessary or duplicate material, incompatible naming or format, missing owning-index coverage, conflicting current guidance or broken references. Audit the actual tree, owning contract and consumers before classifying a defect. Preserve valid historical records under their original conventions; an explicit migration or correction must preserve source identities. Repair confirmed defects in existing owning surfaces, without creating a separate debt register or duplicate report. Genuine failed research, unresolved claims, missing historic evidence and external access limits are not file debt by themselves. Keep scientific validity, evidence quality, execution capability and repository conformance separate. Report the inspected scope rather than inferring absence of debt from CI.

For current direct-child documentation and illustrations, use the [living documentation index](README.md#document-lifecycle-and-navigation) and the existing Markdown inventory to establish ownership. A new guide or supporting illustration with a real indexed owner is a current documentation object, not a reason to rewrite a dated file census. The classification does not grant executable, accepted-data, archive or publication authority.

## Documentation-only research-governance reviews

A claim-review or cross-infrastructure provenance correction may tighten **review expectations** without modifying executable capabilities. Cold-start from current remote main, enumerate proposed changed files and protect the following existing production and executable contracts when the change is explicitly documentation-only: .github/workflows/, .github/runtime/, .github/knowledge/, evidence/, bio_tool/, framework/src/, framework/tests/, workflows/src/, workflows/tests/, data/, registered source/topic profiles, frozen release metadata and CI fixtures.

A prose policy must not silently create a new parser status, mandatory CI check, model/Agent runtime dependency, external login, data acceptance gate or repository writer. A research method described in Markdown is not implemented software until an actual independently tested and reviewed change supplies that capability.

Review repeated observations according to their **actual changes**, not the number of tasks executed:

- Identical relevant evidence: use the existing no-meaningful-delta or no-findings discipline; do not generate a research event to maintain a streak
- Source revision changed but selected content did not: retain the revision and avoid claiming a new scientific finding
- Source text, scientific method or reference changed: re-evaluate the affected claim with pinned versions and a method-specific comparator
- Required source, control or comparator unavailable: preserve a bounded blocked/indeterminate report, not a fabricated negative scientific result
- New independent counterevidence: retain the previous version, correction, dissent and responsible human review
- Third-party catalog and monitor disagree: compare original field and observation times without rewriting accepted production data or the external account

For external standard updates, pin the generic RO-Crate version, specific Workflow/Testing/Run profile, JSON-LD term mappings and consumer behavior **as separate review objects**. Do not retroactively migrate archived v0.4.0 crates, DOIs or accepted receipts merely because a newer upstream version exists.

A documentation-only merge record should include base/head SHAs, exact changed-file inventory, official reference URLs and observation dates, CI outcomes, final main SHA and remaining unknowns. Green documentation CI establishes consistency of these public contracts, **not** a newly certified scientific result.

## Causal-failure investigation and privacy-safe cleanup (2026-10-31)

When GitHub CI fails, **identify the exact violated contract before adding checks or counting incidents**. For repeated failures, pin the per-Run head SHA and historical test/workflow blob, reconstruct inputs against the frozen oracle, classify source grades, and verify the minimum correction against a positive and a negative control. Classify absent original logs as `UNKNOWN` rather than manufacturing a traceback. Use [the eight-stage causal methodology](RESEARCH_METHODOLOGY.md) and [the October 31 source-level investigation](provenance/FAILURE_CAUSAL_REPLAY_2026-10-31.md).

The maintainer controls cleanup of completed Actions runs; repository-owned audit evidence should be purpose-limited, privacy-minimized and falsifiable, rather than retaining private session information, secrets, agent task URLs or entire logs. A disappeared Run ID proves only a difference in current visibility at a stated observation time. Do not infer deletion motives, GitHub operational fault or uninterrupted service from that fact. Distinguish a dated first-party maintainer cleanup statement from provider-authenticated per-ID deletion evidence; append the attribution and scope to the current claim record without rewriting as-of unknowns or historical outcomes. See the [December 10 cleanup attribution](CLAIM_VERIFICATION_GAPS.md#december-10--retrospective-maintainer-attribution-for-missing-actions-runs).

Pre-review documentation changes by comparing the **direct-child** Markdown set in `PUBLIC_DOC_DIRS` to `evidence/profiles/docs.json`; new nested files under `docs/provenance/` do not automatically belong to the direct-child inventory. Do not weaken the fail-closed equality assertion to make an intermediate commit green. The related regression adds neither an Action schedule nor a production executor.

## Pre-publication quality gate for history-replay maintenance (2026-11-02)

A frozen GitHub census and mutable accepted `data/` must be tested in **different time scopes**. Review historical API rows, historical Git Tree Blob SHAs at the **pinned past commit**, and immutable receipts without comparing the old Tree SHAs to today's mutable `candidate.json`, knowledge or event ledger. Validate the **live** accepted state independently with `verify_state(StateRoots(root), require_accepted=True)` and an isolated receipt-tamper negative control. The approved historical Git Tree identities are separately recorded in [historical-production-tree-guards-2026-11-02.json](provenance/historical-production-tree-guards-2026-11-02.json) and the existing dated snapshots remain frozen. A test which merely asserts `is_file()` does not independently prove historical Blob identity or present evidence integrity.

For documentation / historical test fixes, **preflight all affected tests and mutable-state references before any remote ref update**. Prefer constructing a single Git Tree/Commit, confirming its path inventory and expected base SHA, and publishing the complete candidate branch in one fast-forward operation, rather than sequential partial file updates that automatically launch tests against incomplete changes. Git object creation alone is not CI acceptance; the resulting branch must still pass complete independent PR checks. Inspect the exact failed Run/Job/log if any checks turn red, retain the failed Run ID and source SHA, correct the failure rather than masking it or weakening a test, and require green PR validation before merge. Recheck merged-main CI and its skipped conditional Jobs. This is a **maintainer procedure only**; it adds no Actions task, external Agent authority, release, scientific acceptance or production writer.

## 2026-11-07 · Exact file cleanup acceptance

Use the [complete source-pinned classification](taxonomy/COMPLETE_FILE_GOVERNANCE_2026-11-07.md) and [machine register](taxonomy/full-repository-disposition-2026-11-07.json) before proposing a filename change or deletion. Inspect the current remote main Git Tree, the Git ancestors' historical-only paths, metadata and `data/` authority separately. At the pinned review cutoff there were no Git-tracked cache, temporary, log, backup, case-collision or redundant historical paths to remove; six `data/` structural placeholders are **not accepted research results** but remain intentionally tracked. Do not delete any provenance archive, fixed fixture, receipt, event, corrected historical report, official pointer or branch-only proposal to cosmetically reduce file count. This is a `NO_CHANGE_REQUIRED` decision for deletions, not a claim that GitHub Actions caches, artifacts or external Agent scratch spaces have been purged. Any later real problem needs an exact path/Blob, consumer and test before minimal PR changes


## Daily, weekly and monthly evidence maintenance

For periodic reviews, cold-start from the live remote main and pin the observation source separately from the publishing PR and its CI. The [dated provenance register](provenance/README.md) owns observed period populations; this section is a maintainer convention, not a new Workflow or schedule.

- Daily: enumerate native Run identities, actual creation date, attempt and individual Jobs/Artifacts where accessible; separate institutional read-only probes, custom checks, Continuity, Knowledge and Bio. Record NOT_DUE, NOT_OBSERVED_AT_CUTOFF, BLOCKED and UNKNOWN rather than infer success or missed execution. Keep the native logical date separate from the Run creation date.
- Weekly: aggregate unique Run IDs into Monday–Sunday Asia/Shanghai creation-date windows; retain daily witnesses, accepted Receipt/event/archived Candidate joins and explicit exceptions. An elapsed week does not guarantee full historical evidence retention.
- Monthly: use half-open Asia/Shanghai calendar boundaries. Reconcile the exact visible ID set with the previous frozen observation, including disappeared IDs, metadata changes and newly visible Runs. Do not sum overlapping weekly and monthly aggregates, or close a month before its end. Distinguish initial partial repository-origin month, complete elapsed windows and live partial windows.
- For all three periods, distinguish parent Run success, individual Job/Attempt execution, provider Artifact metadata, independent ZIP bytes, accepted Git state and scientific validity. Keep negative evidence and archived cutoffs unchanged. Update living indexes and explicit gap/closure records on the original paths only when a material observation or correction warrants it; do not create activity just to satisfy a cadence.

This procedure does not change the established three assets, either experimental component, native schedules, production authority, institutional configuration or releases. An external maintainer may review, test and propose a PR but may not write accepted data/. For merge acceptance inspect exact changed paths, applicable CI and fresh main; distinguish those checks from a full independent local replay.

## Supporting infrastructure review · 2026-12-05

Review current professional documentation, institutional references, project presence/check contracts, metadata, contribution templates and their bounded tests at least monthly and on relevant interface or external-standard changes. Keep original releases, historical observations and accepted data immutable; corrections to current descriptions do not expand archived DOI scopes. Preserve original `docs/` paths and use logical lifecycle navigation. Institutional endpoint probes, semantic specification review, advisory ecosystem verdicts and independent registration reads are separate evidence classes. No extra schedule, new production permission or new research finding is implied. Unknown external records stay unknown; a no-change review is valid.


## Stable documentation and Evidence navigation

Maintain one primary logical map for root docs, [lessons](lessons/README.md), [provenance](provenance/INDEX.md) and [Evidence package objects](../evidence/README.md). New substantial dated evidence may require a separate evidence file and index entry with exact source cutoff and registered Markdown. Bounded incremental observations may be appended to the existing living provenance policy when sufficient; retain the original ledger and frozen files, and do not duplicate an already retained observation. No folder move or package refactor is justified by presentation alone. The navigation regression checks actual tracked paths; it does not require reclassification of frozen populations or alter the production contract.

## Independent maintenance acceptance

The existing eight-stage methodology governs maintenance evidence as well as replaceable research cases. For a material correction, keep three independently scoped review records in the PR or existing provenance surface, not three repetitions of a single command:

| Review scope | Evidence required | Acceptance limit |
| --- | --- | --- |
| Source and contracts | Pinned base/head, exact diff, independent asset entrypoints and applicable tests; distinguish original four-domain validate from separate Bio, Evidence, Framework and Research Workflows checks | Source review and hosted CI do not establish an independently executed local test |
| Evidence and replay | Source bytes/digests, receipt and event identity joins, prior-state comparison, negative controls and explicit method limitations | Provider log/API agreement is not independently recovered Artifact bytes; a missing Run or Artifact is not proof of nonexecution |
| Integration and remote state | Fresh main, exact PR head, applicable completed checks, unresolved reviews and available server-side policy; after authorized merge, re-read main and applicable push checks, then compare protected paths and accepted state | A merge is not scientific acceptance; post-merge verification is a separate observation |

For each scope record the actual execution environment, source revision, observation cutoff, evidence obtained, failures and omitted checks. Do not describe a previously archived replay as a new independent execution. If a required gate cannot be established, retain PARTIAL or BLOCKED and do not override it; path-filtered jobs not triggered for an unchanged component are not PASS. An observed server-side policy read must distinguish branch metadata, ruleset visibility and unavailable protection detail. Re-read the effective requirements before merge; a connector reporting write access does not establish bypass permission.

Use the existing [provenance policy and recent bounded observations](PROVENANCE.md) and [historical evidence index](provenance/INDEX.md) together. No material change is a valid maintenance outcome. This contract introduces no executable status, schedule, source admission, production writer or release.

## Release preparation and identity review

Archive and release review is need-driven, not a daily, weekly or monthly deliverable. A repository-level source archive, a Python distribution, a portable workflow crate and an external registry/DOI record are distinct publication objects. A candidate tag does not change component versions, authorize uploads or supersede frozen references. The root distribution and frozen citation target remain 0.4.0; experimental distributions have independent versions. If a modified distribution is separately published, review its distribution version rather than distribute different implementation bytes under an already published identity.

When material changes warrant an explicitly authorized release, record in the existing PR or release notes:

- Previous release/tag and exact candidate commit; compare the full tracked tree, describe material changes, preserved assets and experimental maturity, and reconcile the existing changelog without rewriting prior observations.
- Applicable completed CI at the candidate SHA; for path-filtered component checks, identify the tested revision and compare relevant source, fixture and CI identities. Record unexecuted or unavailable checks and require fresh replay where identity or applicability cannot be established.
- Actual build/replay commands and environment, distribution or crate identity, file inventory, archive digest and size where available. Separate independently recovered bytes from provider metadata and source review from runtime verification.
- Third-party fixture/source license and redistribution review, attribution, public-data minimization and publication-boundary preflight. Keep unresolved license or sensitive-content findings as release blockers; a narrow static scan is not a complete security review.
- Distinct citation and external registration scopes. Do not claim an archive or DOI has been published before verification; after authorized publication, read back the exact tag/commit and archive/registry identities and update only current owning metadata where warranted.

A maintenance PR may prepare this review but must not publish a tag, package, archive or external registration. No new CI status, schedule, native write permission or scientific acceptance is introduced. If no material change warrants publication, retain the existing release.

## Scientific-domain expansion SOP — general/category and domain separation

For Protein, Lipid and later reviewed domains, use the established three
software categories, not a new installable distribution for each discipline.

1. DEFINE the domain question, actual analysis unit, bounded semantics and exclusions; PIN source version/bytes and method, document rights and minimization before any retained public input. An unresolved permission or personal/controlled input is a publication blocker.
2. Place deterministic computation and optional human/machine interfaces under Bio Tool, separate scientific-domain contracts under Framework, and reproducible orchestration under Research Workflows. The general Framework engine owns shared software identity and lineage, not domain algorithms or scientific truth. A domain supplies its own report checks without duplicating common logic. Protein and Lipid each have a separate domain contract command under Framework.
3. QUALIFY each input and record declared identity, provenance, unsupported/ambiguous states and negative controls. Do not infer source identity, adoption, biological function or clinical validity from syntactic checks.
4. EXECUTE independent callable component checks and an actual pinned workflow; EVALUATE separately tool execution, domain-contract verdict, general RSE assessment, and scientific acceptance. CLI/TUI share one result and neither accepts native state.
5. AUDIT deterministic replay, byte substitution and overclaim refusals. REVIEW exact diff and source rights; REPLAY on isolated environments and applicable Linux/Windows native CI. Preserve previous domain regression, original CLI/import paths, historical releases, pinned source files, external metadata and production data.
6. Update current owning documentation, source inventory and live path classification in place. New internal domain code is not a new package, external registration, scheduled task or formal data acceptance. Retired prototype identity remains traceable through its immutable source. Only explicitly authorized PR/merge and remote main readback establish engineering delivery.

中文：总目录统一软件职责，学科组件各自维护语义、输入、计算和领域合同；不重造总框架，不影响既有外部路径，不为凑齐领域制造实现或科研结论
