# Life Science Ecosystem Lab

**Research software engineering for life sciences — three established assets, shared RSE and independently developed scientific domains**

生命科学与开放科研软件工程实验室：科研方法固定，研究问题、领域算法及执行者可替换；以实际运行、来源、独立验证和人类审核为证据，不以绿色 CI 代替科学结论

LS is open-source research software, not an Agent runtime, biological inference service or clinical system. GitHub Actions is execution infrastructure; human and heterogeneous Agent collaborators are optional.

## Architecture at a glance / 架构与学科一览

```mermaid
flowchart TB
    subgraph established["Established assets / 三正式资产"]
        direction LR
        K["Knowledge Workflow<br/>ls-knowledge"]
        E["Evidence Tool<br/>ls-evidence"]
        B["Bio Tool<br/>ls-bio"]
    end
    subgraph experimental["Experimental components / 两实验组件"]
        direction LR
        F["RSE Framework<br/>ls-framework"]
        W["Research Workflows<br/>ls-research-workflow"]
    end
    K -->|Guarded native acceptance only| D["Governed data/"]
    classDef establishedStyle fill:#e8f0e9,stroke:#527e6c,color:#18352c
    classDef experimentalStyle fill:#f4ebd8,stroke:#8b764b,color:#473711
    classDef acceptedStyle fill:#173f37,stroke:#173f37,color:#fffdf4
    class K,E,B establishedStyle
    class F,W experimentalStyle
    class D acceptedStyle
```

The grouped assets are distinct software and contract owners, not a dependency graph. Only guarded native Knowledge acceptance may persist governed data. The Protein and Lipid domains are parallel across the Bio Tool, Framework and Research Workflows; use the [domain matrix below](#general-categories-and-scientific-domains) for the exact category-level interfaces. 

图中软件职责与科学领域分别表达，不代表新的依赖链或已执行科研；只有受门禁保护的 Knowledge 原生验收可写入接受态，Protein 与 Lipid 在 Bio Tool、Framework、Research Workflows 三个类别中并行

**Read the software, domain or method / 按软件、科学领域及方法阅读**

- [Software architecture and ownership / 软件架构与职责](docs/ARCHITECTURE.md) · [Public interfaces / 公共接口](docs/PUBLIC_INTERFACES.md)
- [Bio Tool / 生物计算工具](bio_tool/README.md) · [Framework / 工程框架](framework/README.md) · [Research Workflows / 科研工作流](workflows/README.rst) · [Experimental Lipid domain / 实验性脂质领域](lipid/README.rst)
- [Research methodology / 科研方法](docs/RESEARCH_METHODOLOGY.md) · [Evidence replay / 证据复现](docs/EVIDENCE_REPLAY_PROTOCOL.md)

## Start with your task | 按任务开始

- **Use a tool / 使用科研工具** — [Getting Started](docs/GETTING_STARTED.md) has runnable examples; [Public Interfaces](docs/PUBLIC_INTERFACES.md) describes the inputs and outputs. Use the component table to distinguish the three established assets and two experimental categories, and the Protein/Lipid domain matrix
- **Reproduce or review a result / 复现或复核结果** — Start with [Research Methodology](docs/RESEARCH_METHODOLOGY.md), then use [Evidence Replay](docs/EVIDENCE_REPLAY_PROTOCOL.md) and [Verification](docs/VERIFYING_RESULTS.md) to check which claim the evidence can support
- **Contribute or integrate / 贡献或接入** — [Contributing](CONTRIBUTING.md) is the entry point for people; [Agent guidance](AGENTS.md) describes the proposal path for external Agents. A contribution or tool run does not write accepted research state; native Knowledge acceptance is separate

## Software and ownership

| Component | Entry point | Owned behavior |
| --- | --- | --- |
| [Knowledge Workflow](.github/INDEX.md) | `ls-knowledge`, native lifecycle and portable CWL | Source-cited knowledge, graph, memory and guarded accepted-state receipts |
| [Evidence Tool](evidence/README.md) | `ls-evidence` | Evidence collection, validation, static inspection and reports |
| [Bio Tool](bio_tool/README.md) | `ls-bio`, Protein CWL adapters | Bounded Protein FASTA/PDB quality and current experimental Lipid FA/TG annotation calculations |
| [Experimental RSE Framework](framework/README.md) | `ls-framework` | Local byte identity, declared method and lineage contracts; separate Protein and Lipid report-contract checks |
| [Experimental Research Workflows](workflows/README.rst) | `ls-research-workflow` | Fixed-reference Protein file-quality pipeline and independent Lipid composition using the installed local peer CLIs |
| [Experimental Lipid domain guide](lipid/README.rst) | `ls-bio lipid-audit/tui`, `ls-framework assess-lipid`, `ls-research-workflow lipid-annotation-quality` | Domain capabilities in the three existing software categories, not a separate package |

The first three assets belong to the frozen v0.4.0 baseline. The original two experimental components remain separate distributions. The experimental Lipid domain is now implemented inside the established Tool and the two experimental software categories; no fourth distribution remains. Protein and Lipid are parallel domain systems under the shared LS RSE engineering methodology; no physical migration or external platform integration is required. Only guarded native Knowledge acceptance can persist `data/`. The root distribution packages the three established commands; native Knowledge imports shared Evidence helpers. Independently callable does not mean fully decoupled.

Three Python distributions (Python 3.11+, no declared third-party runtime dependencies): `life-science-ecosystem-lab` 0.4.0, `life-sciences-rse-framework` 0.1.0 and `ls-research-workflows` 0.1.0. The current source includes unreleased domain additions; the frozen released identities and scope remain unchanged. See [Architecture](docs/ARCHITECTURE.md) and [Public Interfaces](docs/PUBLIC_INTERFACES.md).

## General categories and scientific domains

| Software category | Protein | Lipid |
| --- | --- | --- |
| Bio Tool | `ls-bio protein-fasta / protein-pdb` | `ls-bio lipid-audit / lipid-tui / lipid-method` |
| Framework | `ls-framework assess-protein` | `ls-framework assess-lipid` |
| Research Workflows | `ls-research-workflow protein-file-quality` | `ls-research-workflow lipid-annotation-quality / lipid-rse-bundle` |

The common RSE engine checks engineering evidence; domain contracts check their own applicable report invariants. Current-source domain additions are unreleased and do not enlarge the frozen v0.4.0 citation or any external registry object. See the [domain-expansion maintenance SOP](docs/MAINTENANCE.md#scientific-domain-expansion-sop--generalcategory-and-domain-separation).

## First use

Run from the repository root in a clean Python environment. CWL replay additionally requires cwltool; online collection requires approved sources and network access.

```sh
python -m pip install --no-deps -e .
ls-evidence --help
ls-knowledge --help
ls-bio --help
python -m pip install --no-deps -e ./framework
ls-framework --help
python -m pip install --no-deps -e ./workflows
ls-research-workflow --help
ls-bio lipid-audit --help
ls-framework assess-lipid --help
ls-research-workflow lipid-annotation-quality --help
```

Use [Getting Started](docs/GETTING_STARTED.md) for complete runnable examples and [component guides](docs/README.md) for input/output contracts. The new workflow takes an independently pinned input SHA-256 and outputs JSON to stdout. Keep transient reports under ignored `build/` or outside the checkout.

## Reusable research methodology

**DEFINE → PIN → QUALIFY → EXECUTE → EVALUATE → AUDIT → REVIEW → REPLAY**

```mermaid
flowchart LR
    M1["DEFINE<br/>定义"] --> M2["PIN<br/>固定"] --> M3["QUALIFY<br/>限定"] --> M4["EXECUTE<br/>执行"]
    M4 --> M5["EVALUATE<br/>评估"] --> M6["AUDIT<br/>审计"] --> M7["REVIEW<br/>复核"] --> M8["REPLAY<br/>重放"]
    classDef phaseStyle fill:#e8f0e9,stroke:#527e6c,color:#18352c
    classDef replayStyle fill:#173f37,stroke:#173f37,color:#fffdf4
    class M1,M2,M3,M4,M5,M6,M7 phaseStyle
    class M8 replayStyle
```

[Research Methodology](docs/RESEARCH_METHODOLOGY.md) fixes evidence stages, not the research domain. Distinguish software correctness, evidence validity, method suitability and scientific validity. `SOURCE_MATCH` means document-topic matching, not biological or causal inference. Preserve failure, abstention and unknowns.

[Scope](docs/SCOPE.md) · [Verification](docs/VERIFYING_RESULTS.md) · [Evidence replay](docs/EVIDENCE_REPLAY_PROTOCOL.md) · [Agent collaboration](docs/AGENT_COLLABORATION.md) · [Agent research case](docs/AGENT_CLUSTER_RESEARCH_CASE.md) · [Review decisions](docs/AGENT_REVIEW_DECISIONS.md)

## How the repository is organized

| Path | Responsibility |
| --- | --- |
| `.github/` | Established Knowledge runtime, native lifecycle, portable CWL/adapters and Actions |
| `evidence/` | Evidence algorithms, reviewed profiles, schemas and field evidence |
| `bio_tool/` | Biological data-processing Tool: Protein and Lipid domain implementation |
| `framework/` | Shared RSE engineering framework and separate scientific-domain contracts |
| `workflows/` | Independent research workflow collection: Protein and Lipid |
| `lipid/` | Domain guide and compatibility navigation only, not an installable package |
| `data/` | Accepted inputs, graph, memory and receipts |
| [`artifacts/`](artifacts/README.md) | Fixed historical Actions artifact identities and reviewed report-byte archive |
| [`artifact-research/`](artifact-research/README.md) | Separate research synthesis over archived evidence, not duplicate source or accepted state |
| `checks/` | Institutional reference and project-owned checks |
| `docs/` | Professional guides, taxonomy, provenance and lessons |
| `tests/` | Established regression and live governance |
| `metadata/` | Reviewed standards and external-record metadata |

## Execution and current evidence

Ten Actions definitions: the original nine and [independent Research Workflows CI](.github/workflows/life-science-research-workflows.yml). The original four-domain aggregate `validate` verdict is unchanged. The independent research CI retains its original Protein job and adds a separate Lipid job on Linux and Windows that installs the three existing software distributions and executes their local CLI composition. Optional general RSE compatibility is a local artifact check; Protein's original workflow remains self-contained. No new schedule or provider integration is introduced. [Daily self-check](docs/DAILY_SELF_CHECK.md) separates institutional references from project contracts; [continuity](.github/workflows/life-science-continuity.yml) checks accepted state. Only authorized native acceptance can persist governed data.

**Dated source observation — 2026-12-02, [65d78185](https://github.com/lostlight530/life-science-ecosystem-lab/commit/65d78185d96eab321694bb935ad40761a6960c55), after [#103](https://github.com/lostlight530/life-science-ecosystem-lab/pull/103) and [#104](https://github.com/lostlight530/life-science-ecosystem-lab/pull/104):** 402 tracked blobs, ten Actions definitions, eight accepted events/receipts through Nov 30, seven archived candidates, four sources, fifteen records, three topics, seventeen entities and twenty-six relations. Four main-push checks succeeded; the conditional Bio pinned-field Job skipped on push after passing on the PR. These are version-bound observations, not live totals or new scientific findings. See [current and historical evidence](docs/README.md) and [open claims](docs/CLAIM_VERIFICATION_GAPS.md).

## Release and citation identity

| Object | DOI | Scope |
| --- | --- | --- |
| [v0.4.0](https://github.com/lostlight530/life-science-ecosystem-lab/releases/tag/v0.4.0) | [10.5281/zenodo.23447089](https://doi.org/10.5281/zenodo.23447089) | Frozen three-asset baseline |
| [v0.5.0](https://github.com/lostlight530/life-science-ecosystem-lab/releases/tag/v0.5.0) | [10.5281/zenodo.23839899](https://doi.org/10.5281/zenodo.23839899) | Repository archive containing the experimental Framework |
| [v0.5.1](https://github.com/lostlight530/life-science-ecosystem-lab/releases/tag/v0.5.1) | [10.5281/zenodo.24249719](https://doi.org/10.5281/zenodo.24249719) | Nov 15 provenance and failure atlas |
| [V1.1](https://github.com/lostlight530/life-science-ecosystem-lab/releases/tag/V1.1) | [10.5281/zenodo.25827789](https://doi.org/10.5281/zenodo.25827789) | December 31 repository archive, distinct from installed component versions and frozen citations |
| Software family | [10.5281/zenodo.23447088](https://doi.org/10.5281/zenodo.23447088) | Concept DOI |
| [WorkflowHub 2347 version 2](https://workflowhub.eu/workflows/2347) | [10.48546/workflowhub.workflow.2347.2](https://doi.org/10.48546/workflowhub.workflow.2347.2) | Frozen portable Knowledge CWL, not the whole repository or new Workflows |

These DOI associations are repository records, not newly verified external responses. [CITATION.cff](CITATION.cff) retains the v0.4.0 citation target. CodeMeta inventories current source components with the root package version and separate experimental versions. New Workflows are not part of previous releases or registrations. See [Standards](docs/STANDARDS.md) and [Interoperability Review](docs/INTEROPERABILITY_REVIEW.md). Registry presence, monitoring and local metadata do not confer scientific certification.

## History, development and responsible use

The LS Git root is 2026-10-16; the February engineering antecedent belongs to a distinct predecessor. Preserve earlier censuses, Agent submissions, failures, corrections and dates in the [taxonomy](docs/taxonomy/README.md), [provenance registry](docs/provenance/README.md), [origin reconstruction](docs/REPOSITORY_HISTORY_AND_PROVENANCE.md) and [failure atlas](docs/lessons/2026-11-15-generalizable-research-software-failure-catalog.md). Their numbers are historical, not live. The first accepted snapshot is anchored by [Run 38995485443](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/38995485443).

[Documentation index](docs/README.md) · [Maintenance](docs/MAINTENANCE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [AGENTS](AGENTS.md) · [Changelog](CHANGELOG.md)

Software source is MIT licensed; the small experimental Lipid reference fixture is attributed separately under CC BY 4.0 (see [data license notice](bio_tool/fixtures/lipid/reference-examples.license.json)). Keep credentials, private material and controlled or personal health data out of public Git and Artifacts. Review exact-head applicable CI before merging; passing checks are not server-enforced protection, registry acceptance or scientific validity.
