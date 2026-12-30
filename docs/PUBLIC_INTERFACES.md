# Public software interfaces

## 中文专业内容对应 / Chinese technical counterpart

**本文件确切边界 / Actual subject:** Knowledge Workflow、Evidence Tool、Bio Tool 与 Framework 提供独立文件和 CLI 界面，不等于一个共享 Agent Runtime

**English owning title:** Public software interfaces

**可核验证据 / Required evidence:** 单独固定执行者、准确源码版本、具体输入 bytes、来源授权、实际命令与返回数据，以及人工接受或拒绝的记录，缺失的外部来源和历史运行日志保持未知 / Preserve independent actor, revision, input, source eligibility, execution and human disposition identities, a documentation check never proves biological truth

| English source section / 原文章节 | 中文专业定位 / Chinese subject map |
| --- | --- |
| Knowledge Workflow (`.github/`) | 该软件研究对象的实现机制与限制 |
| Research Software Evidence Tool (`evidence/`) | 该软件研究对象的实现机制与限制 |
| Bio Tool — Protein and Lipid (`bio_tool/`) | 该软件研究对象的实现机制与限制 |
| Experimental Cross-Domain Software Framework (`framework/`) | 该软件研究对象的实现机制与限制 |
| Experimental Scientific Research Workflows (`workflows/`) | 独立科研计算流程、固定参考实现与输出边界 |
| Composition | 该软件研究对象的实现机制与限制 |
| Common methodological contract across research examples | 该软件研究对象的实现机制与限制 |

**三项正式资产与两项独立实验组件的权责分界 / Three established assets and two experimental components:** 原生 Knowledge Workflow 是唯一受门禁约束的 `data/` 接受路径；Evidence Tool、Bio Tool、实验性 Framework、Research Workflows 和 Agent 提案均不继承生产写入授权 / Only guarded native Knowledge acceptance may persist governed `data/`; neither peer assets, experimental components nor Agent proposals inherit that authority.


[First-use commands](GETTING_STARTED.md) · [Result interpretation](VERIFYING_RESULTS.md) · [Documentation index](README.md)

The released `v0.4.0` baseline publishes three peer software assets under one source-code and release identity. Current source also contains the separately packaged experimental Framework and Research Workflows. All five CLI entry points can be used by researchers and ordinary programs; none requires a configured model, prompt package or external Agent. The root distribution supplies three entry points, not three distinct distributions.

## Knowledge Workflow (`.github/`)

- Production scheduler: `.github/workflows/life-science-knowledge.yml` (GitHub Actions)
- Portable computational part: `.github/knowledge/main.cwl` (CWL 1.2)
- CLI: `ls-knowledge` (or `python -m life_science_ecosystem_lab`)
- Inputs: approved GitHub source registry, topic registry, verified evidence candidate
- Outputs: source-cited knowledge JSON, JSONL graph projection, bounded graph-search responses, reproducible receipts
- Durable authority: repository `data/` and accepted Git history, **not** a transient SQLite index
- Accepted receipt identity: `snapshot_id` identifies content; `execution_id` identifies the actual GitHub/local attempt; `change_kind` describes what changed. Use `ls-knowledge state verify --repository-root . --require-accepted` for a production acceptance claim

Commands:

```sh
ls-knowledge graph project --knowledge build/knowledge.json --output-dir build/graph
ls-knowledge graph verify --dir build/graph --knowledge build/knowledge.json
ls-knowledge graph search --dir build/graph --query monitoring --limit 10 --hops 1
```

The graph projection currently represents directly traceable `SOURCE_MATCH` links between research topics and fixed-commit source documents. It must not be presented as inferred biological or causal knowledge. The FTS5 search index is built locally on demand and is not a network service or privileged database.

## Research Software Evidence Tool (`evidence/`)

- Package and CLI: `evidence` / `ls-evidence`, independently installed using this repository's `pyproject.toml`
- Existing capabilities: approved GitHub source collection, deterministic aggregation, verification, read-only topic discovery and documentation link audits
- External-object interface: `ls-evidence inspect --root <local-repository> --output <report.json> [--markdown report.md] [--sarif report.sarif]`
- Inputs: local research software repository folder (no code is executed); optional standards descriptors within it
- Outputs: machine-readable JSON, human-readable Markdown and SARIF 2.1.0 findings
- Validation boundary: structural static preflight of local references and metadata. External registration, scientific claims, execution reproducibility and full standard conformance remain explicitly unverified

The inspection reads the target without executing its code. The reporting step writes the caller-specified paths, which may be inside the inspected checkout; it does not enforce an output sandbox. Choose an authorized scratch directory or this repository's ignored `build/` directory, not tracked files or accepted `data/`. Its checks are useful for Life Science workflows and other research software, but eligibility for bio.tools is **not** claimed.

## Bio Tool — Protein and Lipid (`bio_tool/`)

- Package and CLI: `bio_tool` / `ls-bio`; separate command from `ls-evidence` and `ls-knowledge`
- Inputs: bounded protein FASTA and first-model PDB coordinate files, caller-supplied local paths
- Operations: residue composition and uncertain code summaries; per-chain observed C-alpha residue inventory
- Outputs: deterministic JSON quality reports with input SHA-256, explicit status and scientific limits
- Portable adapters: `.github/bio/protein-fasta.cwl` and `.github/bio/protein-pdb.cwl`
- Registry metadata source: `metadata/biotools-protein-audit.draft.json`, using real EDAM concepts and the maintainer-observed identifier `biotools:life-science-protein-file-audit`; independent API verification, curation status and OpenEBench evaluation are not claimed
- Protein identity and old published EDAM operations remain scoped to the original tool.
- Lipid: `ls-bio lipid-audit --input PATH`, `ls-bio lipid-tui --input PATH`, `ls-bio lipid-method`; bounded local JSON, FA/TG notation audit, typed uncertainty, read-only TUI and method identity, stdout only. No external database lookup, molecular identification, geometry or clinical inference. See [Bio Tool](../bio_tool/README.md) and the [domain guide](../lipid/README.rst)

## Experimental Cross-Domain Software Framework (`framework/`)

- Package and CLI: separately installed `life-sciences-rse-framework` / `ls-framework`
- Inputs: bounded JSON bundles describing life-science software assets, local SHA-256 identities, methods, lineage, outcomes and proposal-only claims
- Outputs: deterministic `PASS`, `FAIL` or `INDETERMINATE` engineering assessments with typed findings and explicit nonclaims
- Cross-platform contract: text fixtures are pinned to LF bytes and tested on Linux and Windows
- Domain contracts: `ls-framework assess-protein --input PATH --report PATH [--require-pass]` and `ls-framework assess-lipid --input PATH --report PATH [--require-pass]`; separate local report checks, stdout only, no live Bio Tool imports.
- Boundary: no scientific method execution, biological inference, production `data/` writes, external registration or certification
- Release status: experimental version `0.1.0`, not part of the frozen repository `v0.4.0` software DOI or WorkflowHub workflow version

## Experimental Scientific Research Workflows (`workflows/`)

- Distribution `ls-research-workflows` 0.1.0; CLI `ls-research-workflow protein-file-quality --format fasta|pdb --input PATH --sha256 EXPECTED_SHA256` (select one format).
- Input: one nonempty regular protein file, at most 2,000,000 bytes, with fixed lowercase SHA-256; output: JSON stdout on success, error JSON on stderr and nonzero exit on failure.
- Four fixed reference source identities are verified before computation. The report separates input quality, evidence binding, engineering assessment and unreviewed scientific status. Temporary staging is removed; the report alone is not a complete run crate.
- Lipid workflow: `ls-research-workflow lipid-annotation-quality --input PATH --sha256 EXPECTED_SHA256 --tool-sha256 EXPECTED_TOOL_SHA256`; separately callable local Bio Tool and Framework commands, exact report binding, typed domain status and scientific nonclaims. `lipid-rse-bundle` can replay and construct the optional general RSE envelope with `--report`.
- No native persistence, registry authority, biological conclusion or automatic upstream-code update. See [package guide](../workflows/README.rst).

## Composition

The native Knowledge runtime imports shared Evidence helpers as well as calling Evidence through CLI interfaces; independent callable identity does not imply zero source coupling. The Knowledge Workflow may call Evidence as an external command, and independent researchers or CWL tools can call Bio Tool on supplied protein files. Evidence can inspect an unrelated repository without importing the knowledge runtime or relying on its scheduler. The Framework remains separately installed and may assess declared software relationships without importing any of the three released assets. Use explicit CLI/file contracts for new composition; the fixed-reference Protein workflow avoids live legacy imports and the Lipid workflow composes existing installed CLI peers explicitly.

External researchers and Agents may use human- or machine-readable outputs independently. They are not an internal runtime stage and cannot promote findings to accepted knowledge without repository governance and independent verification.
## Common methodological contract across research examples

The domain-neutral `ls-evidence validate-research-case` validates a fixed eight-stage research proposal contract before any case-specific evaluation. It is intentionally not a biological prediction algorithm, scientific ground-truth benchmark or automatic acceptance gate. Current `ls-bio` Protein FASTA/PDB and Lipid FA/TG operations are replaceable domain case adapters; the methodology survives their replacement. See [Research Methodology](RESEARCH_METHODOLOGY.md).

## Experimental Lipid domain (2026-12-26)

The [domain guide](../lipid/README.rst) describes `ls-bio lipid-audit/lipid-tui/lipid-method`,
`ls-framework assess-lipid` and `ls-research-workflow lipid-annotation-quality/lipid-rse-bundle`.
The sibling Protein domain contract `ls-framework assess-protein --input INPUT --report AUDIT` checks source binding and residue report invariants, with uncertainty retained as INDETERMINATE.
The existing three distributions own these interfaces; no `ls-lipid` package is needed.
Inputs are bounded local JSON. The Lipid workflow explicitly composes the two local
peer CLI commands with expected input and Tool-method SHA-256, and output is stdout
only. Original Protein commands and pinned reference workflow stay unchanged.
Domain contract, software receipt, general RSE assessment and scientific acceptance
are separate, and do not create production authority.
