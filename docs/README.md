# Documentation — Life Science Ecosystem Lab

The [repository architecture overview](../README.md#architecture-at-a-glance--架构与学科一览) and [research methodology diagram](../README.md#reusable-research-methodology) are inline reading maps derived from the existing software contracts and evidence method, not new assets or execution records.

[仓库主页](../README.md)的架构与方法导读图引用现有合同，不新增软件资产或执行记录

Use this living information architecture for current guides and historical records. Physical paths and historical identities remain stable. The classification adapts the four Diátaxis documentation purposes (tutorial, how-to, reference, explanation) to research governance and archival evidence; it is a repository navigation convention, not an institutional standard or a new software asset.

## Start here / 当前科研软件与方法

| Primary documentation purpose | Canonical root-level documents |
| --- | --- |
| Tutorials / learning | [GETTING_STARTED](GETTING_STARTED.md) |
| How-to / operation | [DAILY_SELF_CHECK](DAILY_SELF_CHECK.md) · [MAINTENANCE](MAINTENANCE.md) · [PRODUCTION_OPERATIONS](PRODUCTION_OPERATIONS.md) · [EVIDENCE_REPLAY_PROTOCOL](EVIDENCE_REPLAY_PROTOCOL.md) |
| Reference / contracts | [PUBLIC_INTERFACES](PUBLIC_INTERFACES.md) · [SCOPE](SCOPE.md) · [STANDARDS](STANDARDS.md) · [PROVENANCE](PROVENANCE.md) · [VERIFYING_RESULTS](VERIFYING_RESULTS.md) |
| Explanation / architecture | [ARCHITECTURE](ARCHITECTURE.md) · [RESEARCH_METHODOLOGY](RESEARCH_METHODOLOGY.md) · [INTEROPERABILITY_REVIEW](INTEROPERABILITY_REVIEW.md) |
| Governance / review | [AGENT_COLLABORATION](AGENT_COLLABORATION.md) · [CLAIM_VERIFICATION_GAPS](CLAIM_VERIFICATION_GAPS.md) · [AGENT_REVIEW_DECISIONS](AGENT_REVIEW_DECISIONS.md) |
| Research cases / historical records | [ADR-INDEPENDENT-LS-FRAMEWORK](ADR-INDEPENDENT-LS-FRAMEWORK.md) · [AGENT_CLUSTER_RESEARCH_CASE](AGENT_CLUSTER_RESEARCH_CASE.md) · [CLINDER_OBSERVATIONS](CLINDER_OBSERVATIONS.md) · [QI_OBSERVATIONS](QI_OBSERVATIONS.md) · [LIVE_EVIDENCE_DRILL](LIVE_EVIDENCE_DRILL.md) · [NATIVE_CONTINUITY_FIELD_AUDIT](NATIVE_CONTINUITY_FIELD_AUDIT.md) · [PROTEIN_STRUCTURE_FIELD_DEMO](PROTEIN_STRUCTURE_FIELD_DEMO.md) · [REPOSITORY_HISTORY_AND_PROVENANCE](REPOSITORY_HISTORY_AND_PROVENANCE.md) |

The last row contains dated observations and design decisions, not automatically current software claims. The decision ledger and open claims retain history while permitting attributed, additive review.

## Canonical asset guides

| Component | Implementation guide |
| --- | --- |
| Knowledge Workflow | [Native runtime](../.github/INDEX.md) · [Portable CWL](../.github/knowledge/README.md) |
| Evidence Tool | [Evidence CLI and complete module/configuration map](../evidence/README.md) |
| Bio Tool | [Bio CLI / CWL](../bio_tool/README.md) |
| Experimental RSE Framework | [Independent package](../framework/README.md) · [Assurance](../framework/docs/ASSURANCE.md) · [Contract Challenge](../framework/docs/CONTRACT_CHALLENGE.md) |
| Experimental Research Workflows | [Independent package](../workflows/README.rst) · [Independent CI](../.github/workflows/life-science-research-workflows.yml) |
| Experimental Lipid domain | [Domain navigation across existing Tool, Framework and Workflows](../lipid/README.rst) |

## Operations, governance and external interoperability

[Institutional reference checks](../checks/institutional/README.md) · [Project custom checks](../checks/project/README.md) · [Current and historical metadata review](../metadata/standards-status.json) · [Markdown inventory](../evidence/profiles/docs.json) · [Release preparation and identity review](MAINTENANCE.md#release-preparation-and-identity-review)

The owning guides in the primary classification define behavior, maintenance, external standards and contribution authority. Only guarded native Knowledge acceptance may persist governed data; no peer asset, experimental component or Agent proposal inherits that authority.

## Current observation and historical registers

| Evidence surface | Canonical entry |
| --- | --- |
| Current evidence and execution receipts | [Living provenance policy and evidence log](PROVENANCE.md) · [Daily self-check and dated execution receipts](DAILY_SELF_CHECK.md#dated-longitudinal-audit-separate-from-configuration) |
| Dated review lineage — December 11–12 | [#129](https://github.com/lostlight530/life-science-ecosystem-lab/pull/129) · [#130](https://github.com/lostlight530/life-science-ecosystem-lab/pull/130) · [#131](https://github.com/lostlight530/life-science-ecosystem-lab/pull/131) · [#133](https://github.com/lostlight530/life-science-ecosystem-lab/pull/133) · [#134](https://github.com/lostlight530/life-science-ecosystem-lab/pull/134) |
| Provenance — dated Git, PR, Actions, Artifacts, failures and corrections | [Complete file index](provenance/INDEX.md) · [Original living ledger](provenance/README.md) |
| Fixed Actions artifact archive and annual navigation | [Source archive](../artifacts/README.md) · [2026 dated checkpoint](../artifacts/2026/README.md) · [2027 continuation](../artifacts/2027/README.md) · [Research synthesis](../artifact-research/README.md) |
| Taxonomy — original IDs, classification and corrections | [Taxonomy register](taxonomy/README.md) |
| Lessons — transferable research-software failure modes and methods | [Thematic index](lessons/README.md) · [December domain independence and literal identity](lessons/2026-12-26-domain-independence-and-literal-identity.md) |
| Dated source-bound review of documentation/Evidence maintenance | [December 5 report](provenance/2026-12-05-docs-evidence-debt-review.md) |

The 2026-12-02 [main snapshot 65d78185](https://github.com/lostlight530/life-science-ecosystem-lab/commit/65d78185d96eab321694bb935ad40761a6960c55) includes merged PR #103 and #104. Its [dated classification overlay](taxonomy/README.md#2026-12-02--independent-research-development-overlay) preserves the Dec 1 historical baseline. The new package and separate CI are development objects; eight native acceptance events/receipts and seven archived candidates through Nov 30 remain unchanged at that cutoff. No scientific finding is inferred. PR #77 merged the failure atlas; PR #78 closed without merge. These are historical observations, not live counters.

Direct historical entrypoints retained for the existing November 15 navigation contract: [Full History Classification](taxonomy/FULL_HISTORY_CLASSIFICATION_2026-11-15.md) · [Failure Atlas](lessons/2026-11-15-generalizable-research-software-failure-catalog.md).

## Independent and low-frequency file roles

- For live acceptance and the reserved compatibility path, use [Production Operations](PRODUCTION_OPERATIONS.md#accepted-state-locations-and-reserved-compatibility-path). The current accepted state and its receipts are distinct from the read-only Evidence Tool, fixed field tests, and historical Action artifacts.
- The [archive navigation](../artifacts/README.md) binds the frozen catalogs, reviewed report bodies and dated continuations; the [separate research synthesis](../artifact-research/README.md) describes its own source-pinned population, not a rolling duplicate of the archive.
- The [Research Workflows](../workflows/README.rst) reference implementations and [Framework challenge fixtures](../framework/docs/CONTRACT_CHALLENGE.md) retain their independent fixed input and source identities. Protein reference changes require an explicit repin and replay, not file synchronization with the living Bio Tool.
- The [standards-status record](../metadata/standards-status.json) distinguishes local descriptors, proposals and recorded registry observations. Use the frozen CFF and existing public record for their own version; current-source documentation cannot extend external registration scope.

## Nearest directory owners / 目录级导航

| Repository directory | Human-readable owner and maintenance trigger |
| --- | --- |
| [checks/](../checks/) | [Institutional reference](../checks/institutional/README.md) and [project-owned checks](../checks/project/README.md), separate reviewed contracts |
| [metadata/](../metadata/) | [Standards](STANDARDS.md) and [status](../metadata/standards-status.json); distinguish local proposals and recorded registry observations |
| [data/](../data/) | [Accepted-state path map](PRODUCTION_OPERATIONS.md#accepted-state-locations-and-reserved-compatibility-path); current/archived candidates, projections/events, memory, receipts and reserved state; no manual documentation inside accepted machine state |
| [tests/](../tests/) and [fixtures/](../tests/fixtures/) | [Verification](VERIFYING_RESULTS.md) and [path governance](MAINTENANCE.md#file-and-documentation-debt) own test scope; fixed inputs are not new scientific results |
| [artifacts/](../artifacts/README.md) | Annual and frozen catalog/report owner, exact manifest entries only |
| [artifact-research/](../artifact-research/README.md) | Independent fixed-population synthesis; new claims require actual source evidence |
| [lessons/](lessons/README.md), [provenance/](provenance/INDEX.md), [taxonomy/](taxonomy/README.md) | Reusable lessons, dated provenance and historical classification; original observations remain stable |

Children of installed packages and infrastructure are explained by the [native](../.github/INDEX.md), [Evidence](../evidence/README.md), [Bio](../bio_tool/README.md), [Framework](../framework/README.md) and [Research Workflows](../workflows/README.rst) guides. This map avoids unrelated directory files in exact historical inventories, governed state, fixed fixtures and package paths; it changes no publication or write authority.

### Why some directories use an existing owner instead of README

The [reviewed tracked-path gate](../tests/test_full_repository_disposition_2026_11_07.py) keeps its original frozen population while classifying later paths by their current roles; the [Markdown inventory audit](../tests/test_repository_experience.py) assigns public documentation to registered owners. The following directory entries are therefore deliberately routed above rather than inventing unclassified README paths:

- checks/, metadata/, evidence/profiles/, evidence/examples/ and tests/: their actual child files are reviewed configuration, descriptors, examples or tests; a new README at those paths is outside the current tracked-path admission and registered Markdown owner set
- data/: the [native guard](../.github/runtime/life_science_ecosystem_lab/lifecycle/guard.py) admits reviewed subpaths for real accepted state only, not a root documentation file. Navigate its current/archived candidates, knowledge, memories, receipts and reserved state through [Production Operations](PRODUCTION_OPERATIONS.md#accepted-state-locations-and-reserved-compatibility-path)
- framework/docs/ and framework/src/: existing Assurance/Challenge documents explain the component; the [exact reviewed Framework additions](../tests/reviewed_framework_paths.py) do not grant a general new Markdown path
- workflows/src/ and workflows/tests/: the [reviewed Research Workflows namespace](../tests/reviewed_workflow_paths.py) distinguishes installed Python sources, tests and the component's allowed RST/schema paths; do not place an unrelated README inside the source namespace
- artifacts/catalog/, artifacts/reports/ and annual machine bundles: their [archive verifier](../artifacts/verify.py) and [reviewed path inventory](../tests/reviewed_artifact_paths.py) bind exact file membership; use [archive navigation](../artifacts/README.md)

Current direct-child guides in `docs/` can grow when the Markdown inventory registers the file and this index links to it. A direct-child SVG, PNG, JPEG or WebP illustration can belong to this index or to a registered, indexed guide that links to the illustration. The [current documentation role check](../tests/reviewed_documentation_paths.py) verifies these relationships without changing the dated classification. Other namespaces retain their own reviewed roles; a genuine new role outside them requires explicit review. Public-content checks, historical identities and production/package inventories remain separate.

## Document lifecycle and navigation

- Current guides: correct on demonstrated implementation or contract changes, preserve stable paths. Use the [file and documentation debt boundary](MAINTENANCE.md#file-and-documentation-debt) to distinguish repository defects from genuine research/evidence limitations.
- Attributed observations, dated reports, accepted state and machine witnesses: preserve original identities, sources, cutoffs and nonclaims; append corrections rather than replace evidence.
- Use one canonical index per directory. Register new Markdown in the documentation inventory and link new dated evidence or lessons from their owning index in the same reviewed change.
- Keep new substantive provenance observations in separate dated files with machine witnesses where warranted; bounded increments may be appended to the existing living provenance policy when sufficient. Do not extend or duplicate historical ledgers merely for cadence; preserve original content and anchors.
- Never relocate historical files to satisfy a presentation convention. Any physical package or file move requires a separately reviewed dependency, release and replay analysis.

## Contribution and support

[Repository README](../README.md) · [Contribution guide](../CONTRIBUTING.md) · [Issue forms](../.github/ISSUE_TEMPLATE/) · [Security](../SECURITY.md) · [Changelog](../CHANGELOG.md)

**Authority / 权责边界:** documentation describes and indexes evidence; it is not a runtime, production permission, institutional certification or new scientific conclusion.
