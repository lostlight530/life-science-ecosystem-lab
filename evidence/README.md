# Life Science Evidence Tool

[Start here](../docs/GETTING_STARTED.md) · [Tool output and status](../docs/VERIFYING_RESULTS.md) · [Public API](../docs/PUBLIC_INTERFACES.md)

Independent and reusable tool for GitHub-source provenance, change detection, documentation maintenance and reproducible verification

The tool shares a repository with the [knowledge workflow](../.github/README.md) but **does not rely on the workflow scheduler for its own validation**. Its code is in this directory, its root package is `evidence`, and its console entry point is `ls-evidence`

## Logical package and evidence-object map

The flat Python package and its published import/CLI identities are intentional. This map assigns one primary responsibility to each tracked module; it is not a proposal to move files, introduce subpackages, or imply dependency isolation.

| Responsibility | Existing modules |
| --- | --- |
| Entry points and public identity | [__init__.py](__init__.py) · [__main__.py](__main__.py) · [cli.py](cli.py) |
| Collection / transport | [collector.py](collector.py) · [github.py](github.py) · [transport.py](transport.py) · [discovery.py](discovery.py) |
| Evidence processing | [aggregation.py](aggregation.py) · [normalization.py](normalization.py) · [selection.py](selection.py) · [models.py](models.py) |
| Verification and quality | [validation.py](validation.py) · [knowledge_quality.py](knowledge_quality.py) · [inspection.py](inspection.py) |
| Documentation and ecosystem readiness | [documentation.py](documentation.py) · [interoperability.py](interoperability.py) |
| External research proposal contracts | [agent_handoff.py](agent_handoff.py) · [agent_identity.py](agent_identity.py) · [research_case.py](research_case.py) |
| Assurance execution | [daily_selfcheck.py](daily_selfcheck.py) · [daily_custom_runner.py](daily_custom_runner.py) |
| Profile parsing and resolution | [profiles.py](profiles.py) · [workflow_profiles.py](workflow_profiles.py) |

| Non-code authority | Existing paths |
| --- | --- |
| Production source/topic and reviewed workflow-profile authority | [profiles/sources.json](profiles/sources.json) · [profiles/topics.json](profiles/topics.json) · [profiles/workflow-profiles.json](profiles/workflow-profiles.json) |
| Documentation inventory only | [profiles/docs.json](profiles/docs.json) |
| Domain-specific research profile / sample declarations | [profiles/research/protein_structure/sample-manifest.json](profiles/research/protein_structure/sample-manifest.json) · [profiles/research/protein_structure/sources.json](profiles/research/protein_structure/sources.json) · [profiles/research/protein_structure/topics.json](profiles/research/protein_structure/topics.json) |
| Versioned configuration and output schema contracts | [profiles/sources.schema.json](profiles/sources.schema.json) · [profiles/topics.schema.json](profiles/topics.schema.json) · [schemas/candidate-evidence.schema.json](schemas/candidate-evidence.schema.json) · [schemas/workflow-profile.schema.json](schemas/workflow-profile.schema.json) |
| Reproducible examples (not accepted data) | [examples/evidence-records.json](examples/evidence-records.json) · [examples/records/input.json](examples/records/input.json) · [examples/workflow-profile.json](examples/workflow-profile.json) |
| Historical field witnesses (retain original bytes) | [field-tests/2026-10-17-live-readonly.json](field-tests/2026-10-17-live-readonly.json) · [field-tests/2026-10-17-protein-structure-demo.json](field-tests/2026-10-17-protein-structure-demo.json) · [field-tests/2026-10-17/lifemonitor-inspection.json](field-tests/2026-10-17/lifemonitor-inspection.json) · [field-tests/2026-10-17/rnaseq-inspection.json](field-tests/2026-10-17/rnaseq-inspection.json) |

### Dependency and authority boundaries

- The public CLI composes collection, aggregation, validation, inspection, documentation and ecosystem checks; local Knowledge runtime also consumes shared Evidence helpers. Independently callable is not fully decoupled.
- `profiles.py` and `workflow_profiles.py` parse or resolve reviewed configuration; they are not the similarly named `profiles/` data directory. Transport protocols and GitHub implementation are separate from source selection and registry approval.
- `knowledge_quality.py` can bind a knowledge map against an explicitly supplied candidate and topics; a candidate-relative PASS is not remote source authenticity or scientific truth.
- Daily check modules produce reports and invoke reviewed checks; institutional endpoint responses, project execution status and ecosystem preflight verdict remain distinct.
- `field-tests/` contains fixed historical witnesses, `examples/` contains reproducible examples, and `profiles/docs.json` is the current Markdown audit inventory. Longitudinal repository provenance belongs in [docs/provenance](../docs/provenance/INDEX.md), reusable lessons in [docs/lessons](../docs/lessons/README.md), and accepted research state in `data/` under native authority.
- Keep established package layout, imports, CLI names, schema identities, reviewed source/topic profiles and pinned historical field files stable. Update this navigation map when a reviewed path change occurs.
- The four local JSON Schemas declare Draft 2020-12. Their existing `$id` values use earlier path conventions: an identifier is not necessarily a dereferenceable URL. Use the actual tracked schema paths in the table above; retain existing identifiers unless a separately reviewed consumer-compatibility migration is warranted.

### Directory maintenance triggers

- [profiles/](profiles/) and the [Protein research profile](profiles/research/protein_structure/) are reviewed configuration and sample identities; changes require source admission, not a periodic content fill
- [schemas/](schemas/) are versioned local contracts; edit only for reviewed interface changes and corresponding tests
- [examples/](examples/) and [examples/records/](examples/records/) contain reproducible non-production inputs; preserve expected examples unless the contract changes
- [field-tests/](field-tests/) and [the original October 17 subdirectory](field-tests/2026-10-17/) retain observed historical witnesses, not current execution results. Later results belong in the owning provenance or artifact archive

These directories are consumed by the package, profile validator and fixtures; keep unrelated navigation out of exact source and machine inventories. The linked tables above remain their human-readable entry.

## Standalone CLI

```sh
python -m pip install -e .
ls-evidence discover --topic bioinformatics-workflow --output build/discovery.json
ls-evidence audit-docs --root . --files evidence/profiles/docs.json --output build/docs-audit.json
ls-evidence collect --sources evidence/profiles/sources.json --output build/records.json --diagnostics-output build/source-diagnostics.json
ls-evidence aggregate --input build/records.json --topics evidence/profiles/topics.json --diagnostics build/source-diagnostics.json --output build/candidate.json
ls-evidence validate --bundle build/candidate.json
```

`discover` is **advisory only**: returned projects are unapproved and must be reviewed and placed in the versioned source registry before harvesting. The normal collector never searches the internet for undocumented new sources

`audit-docs` verifies a pinned inventory of local Markdown references and preserves a machine-readable report. It inventories external links but **does not mark them reachable**; remote content and external registry records need separate live verification. No issue, PR, workflow, release or registry is edited by the tool

Source records carry approved repository, commit, tree, blob, path, normalized SHA-256, trust, selection rule and observation time. Aggregation excludes observation time from semantic identity, supports cross-repository path uniqueness and produces a verifiable evidence candidate. Failed provenance checks must block projection

### Verification boundary

- The source registry (`profiles/sources.json`) is the authority for permitted repos and documents
- GitHub topic search can propose but never automatically approve a source
- Validation is independent of the scientific meaning of the content
- CLI commands write to caller-selected output paths. Use an authorized scratch/output directory (for example `build/`); do not target accepted `data/`, governed registries or workflow definitions. The tool does not grant native acceptance or Git write authority, and its caller-selected file output is not a filesystem sandbox.
- GitHub Actions runs the tool independently in `../.github/workflows/life-science-evidence.yml`

This is research software **about** workflow evidence, not a biological analysis tool or claim of bio.tools eligibility

## Optional external Agent research proposal

`ls-evidence validate-handoff --input .github/agent-handoff/example-handoff.json --topics evidence/profiles/topics.json` checks the bounded, proposal-only research handoff envelope without importing an Agent framework, searching the web, certifying claims or granting access to accepted `data/`. `AGENT_HANDOFF_SHAPE_VALID_PROPOSAL_ONLY` means format and permission boundaries were checked, **not** that its cited research is accepted. See [Agent collaboration](../docs/AGENT_COLLABORATION.md).

## Independent research software inspection

Inspect a local third-party research software project **without** scheduling the knowledge Workflow or executing third-party code:

```sh
ls-evidence inspect --root /path/to/research-software --output build/report.json --markdown build/report.md --sarif build/report.sarif
```

This checks local README/citation availability, RO-Crate main-entity links and basic Bioschemas JSON-LD identities when present. It records missing optional metadata as warnings and deliberately does **not** certify bio.tools eligibility, external registrations, scientific truth or workflow execution. The inspection itself is read-only; the reporting step writes caller-selected paths. To leave an inspected third-party project untouched, keep those paths outside its checkout. See [public interfaces](../docs/PUBLIC_INTERFACES.md).

## Degraded source observations

For live collection, preserve optional-source diagnostics with `--diagnostics-output` and pass that file to `aggregate --diagnostics`. The CLI sets `projection_eligible=false` when supplied diagnostics are nonempty; the native acceptance gate refuses an ineligible candidate. If the diagnostic file is omitted, aggregation defaults to `diagnostics=[]` and `projection_eligible=true`, even though the remaining records could be only a partial observation. A structurally valid candidate is not proof of complete source collection. The existing [degraded-source regression](../tests/test_degraded_source_and_state.py) verifies the supplied-diagnostic case; see the native read-only recipe in [Getting Started](../docs/GETTING_STARTED.md).

## Offline cross-version quality and interoperability checks

```sh
ls-evidence audit-knowledge --knowledge data/knowledge/current.json --output build/quality.json
ls-evidence audit-knowledge --knowledge data/knowledge/current.json --candidate data/inputs/current/candidate.json --topics evidence/profiles/topics.json --output build/source-bound-quality.json
ls-evidence audit-knowledge --knowledge build/new-knowledge.json --previous data/knowledge/current.json --labels build/review-labels.json --output build/version-quality.json
ls-evidence audit-ecosystem --root . --output build/interop.json
```

`audit-knowledge` validates a bounded knowledge-map envelope, content digest, citation identity, graph projection and coverage counts. With `--previous` it records additions, removals, content changes, source-revision-only changes and topic coverage transitions without automatically inferring scientific novelty. Optional `--labels` accepts `{"schema_version":"1.0.0","cases":[{"topic_id":"workflow-registration","repository":"owner/repo","path":"README.md","relevant":true}]}` for a fixed, reviewer-supplied precision/recall sample; no labels means no precision/recall claim. The audit cannot independently prove upstream excerpt correctness without the complete validated candidate or scientific truth in any case. Exit code 0 means structural PASS, not scientific certification.

`audit-ecosystem` reviews local WorkflowHub RO-Crate/CWL packaging, LifeMonitor test metadata and tool/software descriptors. Its `NOT_VERIFIED` external statuses are intentional until actual registry, monitoring and third-party usage evidence exists. Its result is a local preflight, never platform certification or automatic registration.

## Domain-neutral research methodology case gate

`ls-evidence validate-research-case --input path/to/case.json --output build/case-report.json` checks the eight-stage reproducible research envelope without knowing the input's scientific domain. The output is explicitly `PROPOSAL_SHAPE_ONLY`; it never verifies experimental truth, external input bytes, approval or model quality. See [research methodology](../docs/RESEARCH_METHODOLOGY.md) and `tests/test_research_case.py` for unrelated test domains and negative cases.

## Optional Agent research attribution

`EXTERNAL_AGENT_RESEARCH_HANDOFF` and `RESEARCH_CASE_PROPOSAL` may include the optional, deliberately untrusted `proposer` object with exact fields `agent_label`, `execution_surface` and `assertion: "SELF_DECLARED"`. Absence is backward compatible. Passing validation never authenticates the originating model/runtime or certifies a research claim. The shared policy is implemented in `evidence/agent_identity.py`, with negative tests in both scientific proposal validators. See [cross-agent field study](../docs/AGENT_CLUSTER_RESEARCH_CASE.md).

## General/domain boundary

Evidence remains the source/provenance and static research-software Tool; do
not move molecular algorithms into it. Protein and Lipid computation is owned
by [Bio Tool](../bio_tool/README.md), domain report contracts by
[Framework](../framework/README.md), and local replay by
[Research Workflows](../workflows/README.rst). This is distinct from native
approved-source collection; a new experimental domain sample or public
reference does not automatically extend the native source registry.
