# Life Sciences Cross-Domain Research Software Engineering Framework

## 中文专业证据对应 / Chinese evidence counterpart

**历史或实现对象 / Exact subject:** 独立的 0.1.0 Framework 验证软件工程的输入、关系、版本和失败类型，不提供科学真值认证

**Original English title:** Life Sciences Cross-Domain Research Software Engineering Framework

**证据对象 / Evidence object:** GitHub PR/Run、Tool/Framework 合同、真实研究结果、Agent 自报身份及人工复核应按所属来源和日期分别存放，过去的 failed、closed-unmerged 与 unknown 不能被新文档擦除 / Preserve original objects, chronology, failed and unmerged dispositions, and independently witnessed source evidence

| English original section | 中文阅读定位 |
| --- | --- |
| Independent installation | 独立安装 |
| Input contract | 输入合同 |
| Output contract | 输出合同 |
| Governance | 证据与限界条件 |
| Independent falsification-oriented contract challenge | 证据与限界条件 |
| Strict evidence consumers and safe output boundaries | 证据与限界条件 |

**状态 / Status:** 这是中英双语文档校准，没有新运行任何实验、外部机构验证或生产数据接受 / This is documentation clarification, not new scientific execution, external certification or production acceptance


**Experimental independent software-engineering framework · v0.1.0**

This is the repository-root `framework/` peer, not part of `evidence/`, `bio_tool/`, or the native Knowledge Workflow runtime

**Scope:** life-sciences software interoperability, not biological inference, laboratory sample verification, scientific certification, clinical advice, or a universal science framework

## Directory map / 目录入口

| Directory | Ownership and maintenance trigger |
| --- | --- |
| [docs/](docs/) | [Assurance](docs/ASSURANCE.md) and [contract challenge](docs/CONTRACT_CHALLENGE.md) explain evidence limits |
| [src/](src/) and [src/ls_framework/](src/ls_framework/) | Installed code; general engineering assessment and separate scientific-domain contracts |
| [schemas/](schemas/) | Versioned bundle contract; reviewed interface changes only |
| [fixtures/](fixtures/) and [external-transfer/](fixtures/external-transfer/) | Retained test and attributed sample objects with source/license files; replay without changing input identity |
| [tests/](tests/) | Component regression including refusal and domain checks |

Package and fixed fixture paths have an established role. Do not add unrelated prose navigation inside them or treat fixture replay as new external evidence.

## Independent installation

Python 3.11+, with no runtime dependencies, no LLM, no network and no upstream tools

```sh
python -m pip install --no-deps -e ./framework
python -m unittest discover -s framework/tests -v
ls-framework assess --bundle framework/fixtures/software-cross-domain.json --root framework/fixtures --output build/framework/assessment.json
```

The synthetic fixture declares a genomics input, microscopy input, and integration artifact, then checks their **local file digests**, domain declarations, method identities, lineage and path boundaries

The repository pins text checkout to LF through root `.gitattributes` and runs this contract on Linux and Windows. This is required because fixture SHA-256 values identify exact bytes, not text after platform-specific newline conversion

It does **not** perform a genomic/imaging analysis, authenticate any scientific sample, attest the execution of the declared method, or establish biological truth

## Input contract

One bounded JSON bundle contains exactly kind, schema_version, scope, assets, steps and claims

- Assets require stable id, reviewed life-science domain, kind, declared SHA-256, source id/version and optional path
- Local paths must stay inside the explicit input root and the bytes must match the SHA-256
- An asset with no local path is a **source declaration**, not independently verified data
- A step declares a method identifier/version/digest, inputs, outputs, supported domains and stated execution outcome
- A bundle with multiple assets requires at least one explicit lineage step; otherwise it fails with `MISSING_LINEAGE_STEPS`
- Step identities, reported success and method digests are **declarations**, not independent execution attestation
- A scientific claim may be represented only as `PROPOSAL_ONLY`, never accepted by the framework

## Output contract

- `PASS`: software-contract structure and accessible local byte checks passed, without claims or warnings
- `FAIL`: malformed, unsafe or contradictory software contract, or failed local-byte verification
- `INDETERMINATE`: unverifiable external declarations, unfinished/failed steps, or proposed scientific claims

The report preserves canonical input digest, typed findings, bounded metrics and explicit nonclaims. The `declared_cross_domain_steps` metric counts steps whose **input and output asset domains combined** contain more than one distinct reviewed domain, including a single-input transformation into a different output domain. This counts **declared contracts**, not independently attested executions, scientific integrations, or successful biological methods. A step with `FAILED`, `UNKNOWN` or `NOT_RUN` outcome can still be counted as declared while the overall assessment abstains.
`PASS` is never scientific validity, verified method execution or authority to write `data/`

## Governance

This separately packaged experimental *framework* is additive to the established three assets and is not a fourth Tool. It appears in the v0.5.0 repository archive, but is not separately registered. The later independent Research Workflows collection is a different development object; it reuses a pinned reference copy of the contract engine rather than changing this live interface.
Framework contracts can be consumed by other software, but it cannot promote a proposal to approved sources, production data, third-party registration or scientific fact

The Framework is not included in the repository's frozen `v0.4.0` Zenodo release or WorkflowHub Knowledge Workflow record. A future Framework release or registration would require a separate reviewed version and evidence record

See [the independent ADR](../docs/ADR-INDEPENDENT-LS-FRAMEWORK.md) and independent `.github/workflows/life-science-framework.yml`

## Independent falsification-oriented contract challenge

The [Framework Contract Challenge 001](docs/CONTRACT_CHALLENGE.md) adds reviewed synthetic negative and abstention cases to the independent Framework test suite. It checks source-byte substitution, domain/method incompatibility, incomplete lineage, cyclic dependencies, missing files, failed execution declarations and unauthorized claim promotion without touching existing Workflow/Tool code

```sh
python -m ls_framework.challenge --bundle framework/fixtures/software-cross-domain.json --root framework/fixtures --output build/framework-challenge.json
```

Its report compares expected and actual **software-contract outcomes** and preserves case digests. A passing challenge is not a scientific benchmark, genuine cross-omics integration or an independently verified claim about biology

## Strict evidence consumers and safe output boundaries

The CLI by default exits 0 after either `PASS` or `INDETERMINATE`, since a well-formed abstention is an assessment result. Consumers needing affirmative software-contract checks can add `--require-pass`: `INDETERMINATE` then returns 2, `FAIL` returns 1, and `PASS` returns 0. Always parse the JSON status, not just the process exit code.

Both `ls-framework assess` and `python -m ls_framework.challenge` use one shared `--output` guard and same-directory temporary-file replacement when writing report JSON. Replacing an existing report after a fully flushed write reduces the risk of leaving a truncated prior report when an ordinary write or replacement fails; it is **not** a guarantee against power loss, concurrent writers, or hostile filesystem races. It discovers Git checkout roots by walking ancestors of the working directory, input root, bundle and destination, so `data/` and `.git/` are protected when commands run from a checkout subdirectory or use external inputs. Non-finite and excessively nested JSON fail with structured diagnostics, and output-write failures return a nonzero result instead of an uncaught traceback. This is a refusal guard, not a general filesystem sandbox; arbitrary output paths and concurrent filesystem races are not fully controlled. Use ignored `build/` or isolated scratch. None of these commands attest method execution or biological truth.

The [independent Framework assurance matrix](docs/ASSURANCE.md) complements the existing [synthetic contract challenge](docs/CONTRACT_CHALLENGE.md).

## General and separate domain contracts

The general `ls-framework assess` engine and reviewed domains remain
unchanged. The separately callable `ls-framework assess-lipid --input INPUT
--report AUDIT --require-pass` consumes the Bio Tool's input and report bytes
and independently checks their identity, declared levels, chain totals,
typed results and authority boundary. It imports no Bio Tool algorithm;
a contract PASS is not proof of a molecular identity. A claim exceeding
the supported notation fails, unknown/unsupported cases abstain, and a
scientific conclusion is not accepted. The corresponding `ls-framework assess-protein --input INPUT --report AUDIT
--require-pass` independently checks source binding, FASTA/PDB report
inventories, counts and uncertainty flags; existing Protein Tool and pinned
reference Workflow remain unchanged. This report contract does not reproduce
sequence parsing or molecular geometry.
See [Lipid domain guide](../lipid/README.rst) for the two parallel domains.

### Dated literal-projection correction (2026-12-26)

The Lipid domain evaluator must compare the supported input notation directly
to the reported class, sum, chain composition and explicit double-bond
position/geometry, not merely verify report totals and typed fields. A
rehashed report with the same total but different chain composition is a
concrete false acceptance, not a biological finding. The independent bounded
literal oracle rejects those inconsistencies while retaining unresolved and
unsupported evidence. It imports no Bio Tool implementation, does not
introduce new chemical identification capability and leaves the general
engine and Protein computation unchanged. See the [recorded correction](../docs/PROVENANCE.md#december-26--domain-alignment-current-contract-audit).
