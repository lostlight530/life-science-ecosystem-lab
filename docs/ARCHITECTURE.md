# Life Science Lab · Canonical Architecture

## Established peer assets and experimental domain systems

1. **Knowledge Workflow** — `.github/` is the canonical lifecycle and knowledge runtime. The GitHub Actions workflow controls scheduling, source ingestion, knowledge transformation, state recovery, conditional persistence and receipts; a CWL computational sub-workflow offers portable replay
2. **Evidence Tool** — `evidence/` is an independent Python package and CLI for source identification, immutable provenance, diff/replay, scientific-software documentation checks and independent verdicts
3. **Bio Tool** — `bio_tool/` is an independent Python package and CLI for bounded biological file-quality computation: existing Protein FASTA/PDB with portable CWL adapters, and experimental Lipid FA/TG annotation audit with a read-only terminal review
4. **Framework (experimental)** — `framework/` is an independent Python distribution for *life-sciences cross-domain software engineering contracts*. It is not a Tool, a biological interpretation engine or part of the other three assets. See [ADR](ADR-INDEPENDENT-LS-FRAMEWORK.md)

5. **Research Workflows (experimental)** — `workflows/` is a separate computational workflow distribution with self-contained byte-pinned Protein reference implementations and explicit local Lipid Tool/Framework CLI composition. It has its own read-only CI and no native production authority.

6. **Lipid domain (experimental)** — [domain guide](../lipid/README.rst), not an additional software distribution. Computation lives in `bio_tool/`, domain contract in `framework/`, and workflow in `workflows/`. The original standalone prototype is retained at the immutable [PR #165 source](https://github.com/lostlight530/life-science-ecosystem-lab/tree/32c0b7c3901f38a03ad5c7caa2b240ae9d487df1/lipid).

Each established asset has an independently callable entry point. **No software entity's identity is defined by that call graph**. The root distribution packages the three established assets; native Knowledge imports shared Evidence helpers. Framework and Research Workflows install separately. The Protein workflow uses pinned reference copies; the Lipid workflow explicitly invokes installed local CLI entrypoints without cross-package Python imports.

The frozen `v0.4.0` release and Zenodo DOI cover the three established assets. Framework 0.1.0 appears in later repository archives, but is not a separately registered release. Research Workflows 0.1.0 entered main on 2026-12-02 after v0.5.1. CodeMeta inventories five current source components without expanding earlier DOI or registry scopes.

## 中文架构身份与责任分界 / Bilingual architecture and responsibility boundary

**中文：** 三个已建立的软件资产与两个独立实验组件（Framework、Research Workflows）具有明确的执行与合同身份，`.github/` 中的 Knowledge Workflow 有受门禁保护的生产写入边界，Evidence Tool 与 Bio Tool 是各自可调用的 CLI，Framework 不属于这三个资产的依赖树或 `v0.4.0` 冻结发行范围

**English:** The three established peer assets and two separately packaged experimental components are distinct runtime/contract owners, not a single agent harness or five mutually dependent tools, only the native Knowledge acceptance path may persist governed `data/` after its own validation and approval gates

**中英共同验证规则 / Shared verification rule:** Implementation source and machine receipts decide the behavior of each asset, a cross-asset call or schema pass does not by itself establish an externally accepted research claim, biological correctness, institutional enrollment or a historical release update / 任一层级的通过不得越级充当另一层级的结果

## Independent research development boundary

The experimental [research workflow collection](../workflows/README.rst) is a separate distribution, `ls-research-workflows`, with CLI `ls-research-workflow`. It is not a replacement for the native Knowledge Workflow or a new established asset. Its original four copied modules are commit- and blob-pinned reference implementations; only the new collection owns their update policy. No old package import, native acceptance or external registration is required. The original three-asset and Framework packaging and publication clocks remain distinct.

The original nine Actions definitions remain unchanged by #104; the repository now contains ten. The [new read-only verification definition](../.github/workflows/life-science-research-workflows.yml) owns the experimental package installation and tests. Its original protein job is retained; a separate Lipid job verifies the domain across the existing three distributions and optional shared-framework compatibility. It does not join the original four-domain aggregate verdict, schedule a production task or inherit production permissions. Historical registers retain their nine-definition cutoffs; current governance separately classifies the added automation definition and the narrowly scoped research-workflow source, tests, documentation and schema paths. Path classification is not code approval or scientific acceptance.

## General/domain architecture — 2026-12-26

The [architecture discussion](https://github.com/lostlight530/life-science-ecosystem-lab/pull/164#issuecomment-8085046569) establishes one shared LS RSE layer and parallel Protein and Lipid scientific domains. General RSE owns method, identity, evidence structure and replay mechanisms; domains own applicable scientific semantics, computations, reference cases and acceptance criteria. The domain computation must remain independently callable. The CLI is the machine interface; TUI is an optional human review surface over the same result. Only guarded native Knowledge can accept production data.

The two dimensions are orthogonal: a software category is an owning
implementation surface; a scientific domain supplies independent semantics.
No new distribution is needed for each new discipline.

| Owning category | Protein | Lipid |
| --- | --- | --- |
| Bio Tool, `bio_tool/` | Existing `protein.py`, FASTA/PDB CLI | `lipid.py`, `lipid_cli.py`, FA/TG annotation CLI/TUI |
| LS RSE Framework, `framework/` | Separate `ls_framework/protein.py` report contract; original Tool/Workflow unchanged | Separate `ls_framework/lipid.py` report contract, not a modification of the general engine |
| Research Workflows, `workflows/` | Existing self-contained byte-pinned protein reference pipeline | `ls_research_workflows/lipid.py`, explicit local Bio Tool and Framework CLI composition, tool/input pins |

Protein retains its physical paths, registered bio.tools link, names and
frozen versions; Lipid code is now owned by the corresponding general
software categories, not by a fourth package. No external platform is
integrated. The old standalone Lipid experiment is a separately identified
historical version, not silently rewritten. The MIT code / CC BY 4.0 source
fixture boundary follows the original data bytes into Bio Tool. The hierarchy is implemented through the category-owned modules, public CLI commands, package boundaries and independently exercised tests; it is not inferred from directory names.

中文：总软件类别分别为 Tool、Framework、Workflows；各自拥有学科专用
实现、测试和接口，Protein、Lipid 是横向独立领域，不能混淆领域与包身份。
总框架规定怎样验证，学科规定什么结果满足领域合同；不增加新的独立发行包，
不改变已有 Protein 外部登记、原生 Knowledge 的正式数据接受权限。
新增领域可按此规范扩展，但核酸和糖类目前仍未实现。

## Native lifecycle

`Approved source profiles → Collect → Validate → Aggregate → Project Knowledge → Verify Knowledge → Compare to Active → Archive Superseded → Record Memory → Check World-line → Guarded Apply → Receipt`

The canonical GitHub Actions workflow is **not a mere wrapper around CWL**. The CWL descriptor records a deterministic sub-workflow for portability, not the scheduler, branch authority or state machine

## Reviewed Workflow profiles

`evidence/profiles/workflow-profiles.json` is the closed execution-profile registry shared by the native lifecycle and isolated protein field case. A profile binds an identifier to repository-relative source and topic registries and records whether persistence is allowed. The current reviewed set is deliberately small:

- `native` uses the production source/topic registries and is the only profile eligible for guarded persistence
- `protein_structure` uses the isolated field-case registries, Agent handoff and sample manifest and is always read-only with respect to repository `data/`

Profile resolution validates exact identifiers, repository-relative paths, file existence and content SHA-256 before collection. It does not accept commands, URLs or arbitrary paths. The scheduled lifecycle always resolves `native`; a manual isolated-profile run produces verification artifacts only. Adding another research area requires a reviewed registry/profile change and its own evidence, not a free-form dispatcher value

GitHub-native `data/` holds current evidence, immutable archive, source-cited knowledge, bounded memories, state and receipts. CI fixtures and manual dry-runs do not claim the durable live corpus was updated

## Trust and write boundaries

- Source discovery is read-only and advisory; only source profiles approve GitHub repositories
- Evidence collection requires actual commit, tree, blob and canonical content digest
- The tool cannot change the source registry or write active state
- Internally maintained decision records and historical operating plans are not required for public use and are not part of the release
- The scheduled workflow is eligible to persist only a verified meaningful delta after comparing remote `main`, validating `data/`-only writes and the knowledge output
- Rejected source, incomplete provenance, concurrent main changes or failed validation stop persistence; failed runs are not successful research outcomes

## Standards, scope and external states

The workflow descriptor, RO-Crate, Workflow Testing RO-Crate, Bioschemas, CFF and MIT licensing describe verifiable functionality. They do not by themselves certify clinical validity, external registration, monitoring enrollment or semantic scientific understanding

The repository's minimal `lifemonitor.yaml` enables issue checks and intentionally leaves branch and tag tracking to the existing account-wide global settings. It does not itself prove workflow-test enrollment or recurring monitoring; current external records are tracked separately in [standards status](STANDARDS.md)

## Validation, schedules and external observers

Pull-request validation is an actor-neutral repository authority plane. Four independent read-only jobs validate repository contracts, Knowledge Workflow replay, Evidence Tool behavior and the portable package. A final verdict aggregates their results without preventing any domain from starting. This makes failures complete and inspectable while preserving one strict merge decision

The Framework also has an independent read-only workflow. Its original Linux check name is preserved, while an additional Windows job verifies that line endings do not invalidate byte-addressed fixtures. Root `.gitattributes` defines LF text checkout and explicit binary extensions so digest contracts are reproducible across operating systems

Scheduled checks, external Bots and institutional services are separate execution planes. A Bot PR runs the same repository contracts as a human PR without an identity bypass. LifeMonitor, WorkflowHub, LS Login and other public services may observe or register released assets, but their network, authentication or registration state is never a prerequisite for local required validation. The only intentional job dependency with write authority remains native validation before guarded `data/` apply

## Implementation precedents

- [WorkflowHub Workflow RO-Crate 1.1](https://about.workflowhub.eu/Workflow-RO-Crate/1.1/) — exchange metadata and primary workflow identity
- [Workflow Testing RO-Crate 0.2](https://w3id.org/ro/wftest/0.2) — documented test suites and instances
- [LifeMonitor GitHub App guide](https://lifemonitor.eu/lm_wft_best_practices_github_app) — branch/tag monitoring and issue checks
- [Bioschemas ComputationalWorkflow 1.0](https://bioschemas.org/profiles/ComputationalWorkflow/1.0-RELEASE) — scientific workflow descriptors and formal inputs/outputs
- [nf-core pipeline guidelines](https://nf-co.re/docs/guidelines/pipelines/overview) — testable, versioned, documented scientific workflows
- [Galaxy IWC](https://github.com/galaxyproject/iwc) — executable workflows, workflow tests and release/registry metadata

These are design precedents, not endorsements or proof of external integration

## Rebuildable graph and peer Tool contracts

A validated knowledge map is projected into JSONL topic/source entities and evidenced `SOURCE_MATCH` relations, plus deterministic manifest and accepted-run event records. SQLite FTS5 BM25 and bounded adjacency traversal provide inspectable retrieval. Neither graph rank nor lexical proximity creates a new scientific claim. A separate static `ls-evidence inspect` function accepts third-party local research repositories and emits JSON/Markdown/SARIF findings. External Agents remain outside both native runtimes and may independently read these outputs. See [public interfaces](PUBLIC_INTERFACES.md) and [standards](STANDARDS.md).

## Third independent bioinformatics data-processing plane

The `bio_tool/` software asset exposes `ls-bio` and CWL CommandLineTool wrappers for protein FASTA/PDB files. It has no dependency on accepted `data/`, the Evidence Tool, external Agents or native GitHub scheduling. Outputs are bounded local JSON measurements with input SHA-256 and explicit biological non-claims. The native Workflow and Evidence Tool retain their existing responsibilities and write boundaries. This addition does not change any accepted `data/` snapshot or infer a new biological knowledge edge.

## Repository-level cross-domain research-software contracts

The independent `framework/` owns a *software-contract assessment* boundary, separate from Knowledge Workflow lifecycle authority, Evidence Tool source collection, and Bio Tool scientific data calculation

Its synthetic [contract challenge](../framework/docs/CONTRACT_CHALLENGE.md) is a reproducible adversarial verification set for declaration errors, broken object lineage, byte substitution and proper abstention. The synthetic genomics/microscopy names are metadata context, not proof of a biological integration method

Integration is **optional and explicit** through versioned files or public CLI interfaces; Framework output cannot mutate source/topic registries, `data/` history, external registry status or research acceptance. No Agent identity, cross-domain scientific result, PROV-O/RO-Crate conformance or independent method-execution proof follows from a software-contract PASS

External precedents relevant to this boundary include [FAIR4RS](https://doi.org/10.1038/s41597-022-01710-x), [W3C PROV-O](https://www.w3.org/TR/prov-o/) and [RO-Crate](https://www.researchobject.org/ro-crate/specification). They remain independently governed standards; our custom bundle schema is **not** an official profile of any of them
