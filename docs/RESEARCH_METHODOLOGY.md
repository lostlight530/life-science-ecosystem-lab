# Reusable Research Methodology Contract

This repository is a **research software engineering methodology demonstrator**, not a fixed biological benchmark or a catalog whose scientific significance is measured by the number of supported assays. An illustrative domain can be exchanged without replacing the methods for provenance, reproducibility, evaluation and human authority.

## 八阶段双语语义索引 / Eight-stage bilingual semantic key

`DEFINE` 定义可证伪问题 / falsifiable question · `PIN` 固定输入与版本 / immutable inputs and versions · `QUALIFY` 资格与局限审查 / suitability and limitations · `EXECUTE` 版本绑定的真实执行 / revision-bound execution · `EVALUATE` 单位、对照与不确定性 / metrics, comparator and uncertainty · `AUDIT` 原始证据与独立复核 / inspectable evidence and independent audit · `REVIEW` 人类权限与声明审批 / human claim and write authority · `REPLAY` 可比重放与失败保留 / comparable rerun and retained failure

**不允许的跳跃 / Prohibited promotion:** `PROPOSAL_ONLY` ≠ executed experiment, `PASS` from a local Framework shape check ≠ scientifically valid method, green CI ≠ accepted Knowledge write, DOI or public registry page ≠ independent institutional certification / 方法顺序是审查合同，不是每阶段已经实际完成的声明

**历史边界 / Historical scope:** The November 15 [30-pattern failure catalog](lessons/2026-11-15-generalizable-research-software-failure-catalog.md) is source-pinned research-software experience, not an expansion of the fixed biological dataset or a new accepted prospective scientific observation / 历史样例保留原始失败与时间身份

## Stable lifecycle

| Stage | Required methodological question | Evidence boundary |
| --- | --- | --- |
| DEFINE | What is the falsifiable question, scope and planned non-claim? | Research question; no result assumed |
| PIN | Which immutable inputs, licenses and software revisions are in scope? | Digests, source identities and frozen versions |
| QUALIFY | Are inputs and methods suitable and quality-limited? | Missingness, provenance and known limitations |
| EXECUTE | Was a bounded method run in an identified environment? | Invocations, versions, runtime and output identities |
| EVALUATE | What metric, unit, reference and uncertainty applies? | Experimental reference vs peer model vs simulation separated |
| AUDIT | Can another party inspect source, method, results and failures? | Inspectable receipts and independently checkable evidence |
| REVIEW | Who can approve a claim, a registry change and a production write? | Human/repository governance, not Agent self-certification |
| REPLAY | Does repeat execution or a later version change the outcome? | Idempotence, version differences and explicit uncertainty |

The **eight stage names and required audit boundaries remain invariant**. Domain adapters, algorithms, datasets, measurable properties and examples vary. A method may fail or be inapplicable in a given case; reasons and evidence must be retained rather than overwritten with `PASS`.

The [cross-asset evidence replay protocol](EVIDENCE_REPLAY_PROTOCOL.md) turns these method stages into a concrete, read-only multi-asset validation and negative-control worksheet. It remains distinct from new executable gates, formal scientific acceptance or a demonstrated generalization benchmark.

### Failure causality and post-retention replay — project review contract (2026-10-31)

**Goal:** explain and test *why* a particular failure occurred. Accumulating red CI counts or demanding permanent retention of every historical run is not the research result. A maintainer may clean up completed GitHub Actions runs; the audit may retain only privacy-minimized, source-graded findings sufficient to reproduce the decisive failure mechanism. An unavailable Run/log does not imply a malicious deletion, GitHub outage or falsified previous observation.

Apply the unchanged eight stages to a **causal case** rather than to a dashboard percentage:

| Stage | Required failure investigation |
| --- | --- |
| DEFINE | Name the exact failed claim/contract, unit of analysis, expected outcome and plausible competing causes |
| PIN | Freeze the triggering Git SHA, *historical* source files, test/oracle version, known Run/attempt IDs and observation clocks |
| QUALIFY | Grade surviving raw Git trees, API snapshots, runner logs, retrospective notes and private/third-party assertions **separately** |
| EXECUTE | Recreate the smallest contradicting input at the pinned revision or use explicit synthetic controls when original logs cannot be obtained |
| EVALUATE | Compare counterexamples and repaired controls **under the same oracle**; distinguish repeated failures from independent defect types |
| AUDIT | Record source identity, exact transformations, disappearing/expired evidence and privacy omissions without changing frozen archives |
| REVIEW | Permit **REVISED**, **BLOCKED** or **UNKNOWN** when causes remain underdetermined; human owners decide retention, production and scientific claims |
| REPLAY | Recompute the narrow invariant offline, record what needs network/old logs, and detect regressions without mandatory model/API access |

A credible correction requires (a) an immutable counterexample, (b) the invariant that rejects it, (c) the smallest change restoring that invariant, (d) an unchanged-or-versioned oracle, and (e) explicit residual uncertainty. If an original Runner log is lost but historical tree + manifest + test can be checked, describe that as **deterministic source-level causal reconstruction**, not verbatim runner-log attestation or scientific replication.

**Separation of concerns:** a document-inventory failure tests a repository contract, not Bio Tool computation; a source-linked Knowledge `APPLIED` does not prove scientific novelty; a CI green after correction proves the bounded engineering check; and two errors of opposite polarity under one equality test are not independent scientific discoveries.

For specific, independently reconstructed historical negative and positive controls, see [the 2026-10-31 causal field audit](provenance/FAILURE_CAUSAL_REPLAY_2026-10-31.md) and [offline synthetic/archival test](../tests/test_failure_causal_replay.py). This prose does not grant an Agent execution identity, new CI gate, production write, external certification or mandatory historical Run retention.

#### Time-varying identities, statistics and cross-repository predecessor claims

A GitHub workflow numeric ID can keep its identity while its **display name changes**; use the run-specific name at its observation time and never join a single current name across an archive. Recompute medians from the complete sorted group, preserving members, unit, scope, clock and original error. An old snapshot and later correction should remain distinguishable and source graded.

For predecessor claims, independent public Git/PR/Run evidence from a *different repository* can support the existence of earlier engineering activity, but cannot alone establish a common Git ancestor, identical code lineage, private Jules task execution or Agent identity. Similar-looking workflow filenames also need exact path distinction (`brain-evolution.yml` is not `brain_evolution.yml`). Protect private task URLs, account details, email addresses, tokens, raw logs, and user/Agent identifiers unnecessary to the claim; keep only public object IDs, bounded technical paths, digests and statuses required for an audit.

## Three independently callable software assets

- **Knowledge Workflow** manages approved-source ingestion, extractive graph, longitudinal state transitions, receipts and Git-backed replay. Its `data/` acceptance is never delegated to a research case.
- **Evidence Tool** provides the reusable method contract interface `ls-evidence validate-research-case`, alongside source, software, knowledge and interoperability audits.
- **Bio Tool** is one executable scientific data-processing adapter family. Its FASTA/PDB methods are concrete field proofs, not the definition or full scope of the methodology; new experimental domains require real implementations and independent benchmarks.

External Agents may formulate hypotheses, search methods, organize source evidence, draft runnable protocols and recommend reviews. Their contribution remains `PROPOSAL_ONLY`. No shape validator can certify real experimental execution or peer review.

## Domain-neutral, proposal-only validation

The `RESEARCH_CASE_PROPOSAL` v1.0.0 JSON envelope must declare domain, question, input SHA-256 and format, frozen method version/software commit/parameter digest, stages, execution state, metrics with units and reference type (if run), limitations, and pending human review. The same validator handles scientific workflow software and biological data processing without branching on the domain label.

```sh
ls-evidence validate-research-case --input path/to/research-case.json --output build/case-shape-report.json
python -m unittest discover -s tests -p 'test_research_case.py' -v
```

`PASS` means **proposal structure only**, never real input digest verification, method appropriateness, execution proof, statistical validity, scientific novelty, clinical applicability, independent registration or approval. For an executed case, downstream adapters and reviewers must verify the actual bytes, outputs and method-specific measurements separately; the contract deliberately cannot know the scientific meaning of every possible metric.

## Replaceable examples and genuine generalizability

The current fixed Protein examples illustrate data-quality computation and pinned Git identity. The selected public Lipid reference annotations illustrate differing molecular-annotation levels and a method/input-pinned execution; the seven fields are not independent molecular observations. Both share the same eight stages and separate domain contracts. The scientific-workflow corpus further illustrates evidence/knowledge lifecycle and replay. These prove specific contracts in particular cases—not generalized biological or scientific correctness. Replacing the examples to test transferability must retain fixed core gates while documenting new failure modes, negative controls, reference sets, measurement limitations and independent reviewer evidence. Example choice can vary; **sampling and scientific conclusions still require an explicit, reproducible design**.

Synthetic fixtures are permitted only for labeled software-contract regression. They cannot be presented as field samples, external observations, benchmark ground truth or evidence for a scientific conclusion. A field case described as real must bind the actual source bytes to an immutable source identity and digest, preserve licensing and measurement limits, and retain negative or failed outcomes without substituting fabricated success data.

Architecture of method transfer: software categories own computation, contract and workflow respectively; scientific domains own independent semantics, eligible data, reference cases and acceptance criteria. Protein and Lipid are source-backed engineering cases, not evidence that every scientific domain has been implemented. Follow the [domain expansion SOP](MAINTENANCE.md#scientific-domain-expansion-sop--generalcategory-and-domain-separation).

## Cross-version durability

Distinguish document revision-only change from changed source content, method version from data version, and rerun execution identity from accepted content identity. Log unverified hypotheses separately from measured outcomes. Never infer durable scheduled production from one green CI run. A DOI, workflow registry identifier, external GitHub App installation or software citation describes a different layer from scientific method validation.

This is a publicly reproducible software research method, not an assertion of unpublished experimental results.

## Heterogeneous Agent cohort as a replaceable research case

[Three actual public Agent contributions](AGENT_CLUSTER_RESEARCH_CASE.md) form a study of proposal provenance, attribution, review, correction and integration under the **same fixed eight-stage method**. This is a research-software collaboration field case; it does not prove that three authenticated independent Agent runtimes reproduced a biological ground truth. The [decision ledger](AGENT_REVIEW_DECISIONS.md) distinguishes revised technical claims, validated engineering changes, observer-only statements and remaining unknowns. The research question and falsification plan may be transferred to another domain without changing the underlying method.

## Life-sciences cross-domain *software* interoperability experiment

The independent [Framework](../framework/README.md) deliberately separates the subject of a software-engineering test from the biology of the example. In the first study the testable property is whether diverse life-sciences software artifacts can share a typed, bounded, versioned dependency contract

DEFINE states the falsifiable interoperability failure; PIN freezes input bytes, contract and oracle versions; QUALIFY determines what was actually observed; EXECUTE invokes only the offline contract evaluator; EVALUATE compares explicit expected and observed machine statuses; AUDIT examines false acceptance, false rejection and skipped cases; REVIEW preserves authority and dissent; REPLAY compares timestamp-free reports

The [synthetic mutation challenge](../framework/docs/CONTRACT_CHALLENGE.md) establishes only regression performance over hand-authored examples. If later experiments use real public omics, image or clinical-adjacent data software, they require appropriately licensed, non-sensitive, independently reviewed fixtures and domain-appropriate validation; no sample or scientific claim is promoted solely from the Framework's green contract verdict

## Claim admission and falsification review — non-executable policy

The fixed eight-stage methodology is not a promise that every domain supports the same biological measurements. The following is a **human-review protocol**, not a new CLI, schema, CI gate, research result or delegation of approval authority.

### Claim review record

Before judging a substantive proposition, identify all of its independently reviewable parts:

| Field | What must be stated | Invalid substitute |
| --- | --- | --- |
| Exact claim | Proposition, scope, subject/population, observation period and proposed non-claim | Calling a whole Agent or repository verified |
| Falsifier | A plausible contrary observation and an alternative explanation | Treating a passing CI job as the scientific hypothesis |
| Frozen inputs | Source identity, exact object, byte digest, version, license and inclusion/exclusion rule | A mutable branch as a frozen scientific input |
| Method | Algorithm, version, parameters, intended operating range and prerequisites | A method name with no suitability check |
| Execution | Who or what ran which version, on which surface, with identified outputs | An Agent narrative in lieu of an execution record |
| Evaluation | Baseline, independent reference, metric, unit, denominator, uncertainty and negative controls | Cherry-picked successful output without a comparator |
| Decision | Reviewer, reasoning, dissent, limitations, exact outcome and authority | Schema-valid Handoff interpreted as scientific approval |
| Replay | Which bytes and decisions can be independently repeated, and which cannot | Reproducing JSON serialization as scientific replication |

A negative or inconclusive result can be scientifically useful. A case that lacks an appropriate reference may be sound research documentation while its scientific inference remains unsupported.

### Four orthogonal proof obligations

| Obligation | What it checks | What it does not prove |
| --- | --- | --- |
| **Software correctness** | An implementation respects declared input/output, status, failure and deterministic tests on identified inputs | Its algorithm is suitable for the scientific question |
| **Evidence integrity** | Identified objects, digests, provenance, receipts and transformations are consistent and inspectable | The source author is correct or the method was appropriate |
| **Method suitability** | Sampling, assumptions, measurement design, controls and known bias fit the specific question | The observed scientific result has already been independently reproduced |
| **Scientific validity** | Domain-relevant comparison, a justified reference, limitations, uncertainty and falsification actually support a bounded scientific proposition | A general biological conclusion, clinical use or permanent certification |

These are independent proof obligations, **not** additive scores. In particular, a syntactically valid Git SHA is not a verified Git object; a valid FASTA/PDB file is not a correct fold; a source-linked topic match is not a biological causal relationship; successful Framework output is not proof that a declared external computation happened.

### Review language and state mapping

The following are **prose labels for decisions, not implemented machine enums**:

- **PROPOSED:** explicit falsifiable question and protocol; no accepted result
- **OBSERVED:** dated source or execution evidence with scope and provenance
- **ENGINEERING_VERIFIED:** the identified code/evidence contract passed on pinned inputs, no scientific inference
- **SCIENTIFICALLY_EVALUATED:** a domain-appropriate comparison was performed; positive, negative and inconclusive outcomes remain possible
- **REVIEW_ACCEPTED_WITH_SCOPE:** an authorized review accepted an exact bounded statement, not the Agent as a permanent trusted authority
- **REVISED / CONTRADICTED:** a prior assertion was revised or refuted, preserving original and correction
- **INDETERMINATE / BLOCKED:** required source, comparator, method or execution evidence is unavailable or inadequate
- **NO_FINDINGS:** the declared bounded inquiry ended without a supported finding, and without manufacturing a new result

The existing production **APPLIED** outcome concerns Git-accepted knowledge state, not scientific endorsement. External registry **ACCEPTED** is a status belonging to that service. Neither is an alias of REVIEW_ACCEPTED_WITH_SCOPE.

### Evaluation design, controls and stopping

Before examining experimental outcomes, specify unit of analysis (source document, file, repository, version, run, sample or independently observed Agent contribution), comparator, explicit pass/fail or abstention criteria, treatment of missing data and conditions for stopping. For a ratio, preserve **numerator and denominator**; for a repeated-run statistic, preserve window, successful, failed, timed-out, canceled, no-change and superseded attempts separately.

A corrupted digest is a valid negative control for an integrity checker, **not** proof that a biological hypothesis failed. A deliberately malformed FASTA/PDB input tests parser rejection, not model accuracy. Two agreeing Agent texts demonstrate agreement of statements, not independently authenticated execution or independent scientific replication.

An experiment must be allowed to stop with BLOCKED, NO_FINDINGS or an inconclusive decision. Do not expand a dataset, select a different metric or invent a repository change merely to maintain apparent research continuity. Preserve conflicting observations and reviewer disagreement. Distinguish hypothesis development from the versioned protocol used to evaluate a particular hypothesis.

### Cross-domain transferability experiment

To test that this method genuinely transfers, hold the eight review stages and authority rules constant while varying domain data, algorithms, expected failures and measurement methods. Report what is invariant, what requires domain adaptation, and which limitations invalidate a proposed transfer. Compare error classification, refusal behavior, provenance recoverability and **independent review of exact scoped claims**, not matching JSON key names alone.

This review policy is project-owned. External [FAIR4RS v1.0](https://doi.org/10.15497/RDA00068) recommends version-specific research software identities and detailed provenance, while [W3C PROV-O](https://www.w3.org/TR/prov-o/) distinguishes entities, activities and agents. Neither reference accredits LS or makes these Markdown review labels an implemented formal standard.
