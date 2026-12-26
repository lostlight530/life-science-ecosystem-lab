# Life Science Ecosystem Lab

**Research software engineering for life sciences — three established assets, shared RSE and independently developed scientific domains**

生命科学与开放科研软件工程实验室：科研方法固定，研究问题、领域算法及执行者可替换；以实际运行、来源、独立验证和人类审核为证据，不以绿色 CI 代替科学结论。

LS is open-source research software, not an Agent runtime, biological inference service or clinical system. GitHub Actions is execution infrastructure; human and heterogeneous Agent collaborators are optional.

## Start with your task | 按任务开始

- **Use a tool / 使用科研工具** — [Getting Started](docs/GETTING_STARTED.md) has runnable examples; [Public Interfaces](docs/PUBLIC_INTERFACES.md) describes the inputs and outputs. Use the component table below to distinguish the three established assets from the two experiments
- **Reproduce or review a result / 复现或复核结果** — Start with [Research Methodology](docs/RESEARCH_METHODOLOGY.md), then use [Evidence Replay](docs/EVIDENCE_REPLAY_PROTOCOL.md) and [Verification](docs/VERIFYING_RESULTS.md) to check which claim the evidence can support
- **Contribute or integrate / 贡献或接入** — [Contributing](CONTRIBUTING.md) is the entry point for people; [Agent guidance](AGENTS.md) describes the proposal path for external Agents. A contribution or tool run does not write accepted research state; native Knowledge acceptance is separate

## Software and ownership

| Component | Entry point | Owned behavior |
| --- | --- | --- |
| [Knowledge Workflow](.github/README.md) | `ls-knowledge`, native lifecycle and portable CWL | Source-cited knowledge, graph, memory and guarded accepted-state receipts |
| [Evidence Tool](evidence/README.md) | `ls-evidence` | Evidence collection, validation, static inspection and reports |
| [Bio Tool](bio_tool/README.md) | `ls-bio`, CWL adapters | Bounded protein FASTA/PDB quality calculations |
| [Experimental RSE Framework](framework/README.md) | `ls-framework` | Local byte identity, declared method and lineage contracts |
| [Experimental Research Workflows](workflows/README.rst) | `ls-research-workflow` | First independent protein file-quality pipeline using fixed reference code |
| [Experimental Lipid domain](lipid/README.rst) | `ls-lipid`, `ls-lipid-contract`, `ls-lipid-workflow` | Bounded FA/TG annotation audit, terminal review and pinned workflow |

The first three assets belong to the frozen v0.4.0 baseline. The original two experimental components and the new experimental Lipid domain do not change the three established assets. Protein and Lipid are parallel domain systems under the shared LS RSE engineering methodology; no physical migration or external platform integration is required. Only guarded native Knowledge acceptance can persist `data/`. The root distribution packages the three established commands; native Knowledge imports shared Evidence helpers. Independently callable does not mean fully decoupled.

Four Python distributions (Python 3.11+, no declared third-party runtime dependencies): `life-science-ecosystem-lab` 0.4.0, `life-sciences-rse-framework` 0.1.0 `ls-research-workflows` 0.1.0, and the independent `ls-lipid` 0.1.0 candidate. See [Architecture](docs/ARCHITECTURE.md) and [Public Interfaces](docs/PUBLIC_INTERFACES.md).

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
python -m pip install --no-deps ./lipid
ls-lipid --help
ls-lipid-contract --help
ls-lipid-workflow --help
```

Use [Getting Started](docs/GETTING_STARTED.md) for complete runnable examples and [component guides](docs/README.md) for input/output contracts. The new workflow takes an independently pinned input SHA-256 and outputs JSON to stdout. Keep transient reports under ignored `build/` or outside the checkout.

## Reusable research methodology

**DEFINE → PIN → QUALIFY → EXECUTE → EVALUATE → AUDIT → REVIEW → REPLAY**

[Research Methodology](docs/RESEARCH_METHODOLOGY.md) fixes evidence stages, not the research domain. Distinguish software correctness, evidence validity, method suitability and scientific validity. `SOURCE_MATCH` means document-topic matching, not biological or causal inference. Preserve failure, abstention and unknowns.

[Scope](docs/SCOPE.md) · [Verification](docs/VERIFYING_RESULTS.md) · [Evidence replay](docs/EVIDENCE_REPLAY_PROTOCOL.md) · [Agent collaboration](docs/AGENT_COLLABORATION.md) · [Agent research case](docs/AGENT_CLUSTER_RESEARCH_CASE.md) · [Review decisions](docs/AGENT_REVIEW_DECISIONS.md)

## How the repository is organized

| Path | Responsibility |
| --- | --- |
| `.github/` | Established Knowledge runtime, native lifecycle, portable CWL/adapters and Actions |
| `evidence/` | Evidence algorithms, reviewed profiles, schemas and field evidence |
| `bio_tool/` | Protein-file computation |
| `framework/` | Independent experimental RSE package, tests and fixtures |
| `workflows/` | Independent experimental computational workflow package and tests |
| `lipid/` | Independent experimental lipid Tool, domain contract, Workflow and TUI |
| `data/` | Accepted inputs, graph, memory and receipts |
| `checks/` | Institutional reference and project-owned checks |
| `docs/` | Professional guides, taxonomy, provenance and lessons |
| `tests/` | Established regression and live governance |
| `metadata/` | Reviewed standards and external-record metadata |

## Execution and current evidence

Ten Actions definitions: the original nine and [independent Research Workflows CI](.github/workflows/life-science-research-workflows.yml). The original four-domain aggregate `validate` verdict is unchanged. The independent research CI retains its original Protein job and adds a separately installed Lipid job on Linux and Windows. Lipid's general RSE compatibility is an explicit local artifact check, not a mandatory runtime dependency. No new schedule or provider integration is introduced. [Daily self-check](docs/DAILY_SELF_CHECK.md) separates institutional references from project contracts; [continuity](.github/workflows/life-science-continuity.yml) checks accepted state. Only authorized native acceptance can persist governed data.

**Dated source observation — 2026-12-02, [65d78185](https://github.com/lostlight530/life-science-ecosystem-lab/commit/65d78185d96eab321694bb935ad40761a6960c55), after [#103](https://github.com/lostlight530/life-science-ecosystem-lab/pull/103) and [#104](https://github.com/lostlight530/life-science-ecosystem-lab/pull/104):** 402 tracked blobs, ten Actions definitions, eight accepted events/receipts through Nov 30, seven archived candidates, four sources, fifteen records, three topics, seventeen entities and twenty-six relations. Four main-push checks succeeded; the conditional Bio pinned-field Job skipped on push after passing on the PR. These are version-bound observations, not live totals or new scientific findings. See [current and historical evidence](docs/README.md) and [open claims](docs/CLAIM_VERIFICATION_GAPS.md).

## Release and citation identity

| Object | DOI | Scope |
| --- | --- | --- |
| [v0.4.0](https://github.com/lostlight530/life-science-ecosystem-lab/releases/tag/v0.4.0) | [10.5281/zenodo.23447089](https://doi.org/10.5281/zenodo.23447089) | Frozen three-asset baseline |
| [v0.5.0](https://github.com/lostlight530/life-science-ecosystem-lab/releases/tag/v0.5.0) | [10.5281/zenodo.23839899](https://doi.org/10.5281/zenodo.23839899) | Repository archive containing the experimental Framework |
| [v0.5.1](https://github.com/lostlight530/life-science-ecosystem-lab/releases/tag/v0.5.1) | [10.5281/zenodo.24249719](https://doi.org/10.5281/zenodo.24249719) | Nov 15 provenance and failure atlas |
| Software family | [10.5281/zenodo.23447088](https://doi.org/10.5281/zenodo.23447088) | Concept DOI |
| [WorkflowHub 2347 version 2](https://workflowhub.eu/workflows/2347) | [10.48546/workflowhub.workflow.2347.2](https://doi.org/10.48546/workflowhub.workflow.2347.2) | Frozen portable Knowledge CWL, not the whole repository or new Workflows |

These DOI associations are repository records, not newly verified external responses. [CITATION.cff](CITATION.cff) retains the v0.4.0 citation target. CodeMeta inventories current source components with the root package version and separate experimental versions. New Workflows are not part of previous releases or registrations. See [Standards](docs/STANDARDS.md) and [Interoperability Review](docs/INTEROPERABILITY_REVIEW.md). Registry presence, monitoring and local metadata do not confer scientific certification.

## History, development and responsible use

The LS Git root is 2026-10-16; the February engineering antecedent belongs to a distinct predecessor. Preserve earlier censuses, Agent submissions, failures, corrections and dates in the [taxonomy](docs/taxonomy/README.md), [provenance registry](docs/provenance/README.md), [origin reconstruction](docs/REPOSITORY_HISTORY_AND_PROVENANCE.md) and [failure atlas](docs/lessons/2026-11-15-generalizable-research-software-failure-catalog.md). Their numbers are historical, not live. The first accepted snapshot is anchored by [Run 38995485443](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/38995485443).

[Documentation index](docs/README.md) · [Maintenance](docs/MAINTENANCE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [AGENTS](AGENTS.md) · [Changelog](CHANGELOG.md)

Software source is MIT licensed; the small experimental Lipid reference fixture is attributed separately under CC BY 4.0 (see [data license notice](lipid/fixtures/reference-examples.license.json)). Keep credentials, private material and controlled or personal health data out of public Git and Artifacts. Review exact-head applicable CI before merging; passing checks are not server-enforced protection, registry acceptance or scientific validity.
