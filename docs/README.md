# Documentation — Life Science Ecosystem Lab

Current navigation reviewed 2026-12-05. Use owning guides for software behavior and dated registers for evidence. Historical counts, Agent observations and accepted data have distinct authority.

## Start here / 当前科研软件与方法

| Task | Guide |
| --- | --- |
| Understand three established assets, two experimental components and state authority | [Architecture](ARCHITECTURE.md) |
| Install three distributions and five CLI entry points | [Getting Started](GETTING_STARTED.md) · [Public Interfaces](PUBLIC_INTERFACES.md) |
| Understand DEFINE–REPLAY and scientific nonclaims | [Research Methodology](RESEARCH_METHODOLOGY.md) · [Scope](SCOPE.md) |
| Interpret results and unknowns | [Verification](VERIFYING_RESULTS.md) · [Open Claims](CLAIM_VERIFICATION_GAPS.md) |
| Replay and assess evidence | [Evidence Replay Protocol](EVIDENCE_REPLAY_PROTOCOL.md) · [Provenance Policy](PROVENANCE.md) |

## Canonical asset guides

| Component | Guide |
| --- | --- |
| Knowledge Workflow | [Native runtime](../.github/README.md) · [Portable CWL](../.github/knowledge/README.md) · [Production Operations](PRODUCTION_OPERATIONS.md) |
| Evidence Tool | [Evidence CLI](../evidence/README.md) · [Read-only Field Drill](LIVE_EVIDENCE_DRILL.md) |
| Bio Tool | [Bio CLI / CWL](../bio_tool/README.md) · [Protein Field Demo](PROTEIN_STRUCTURE_FIELD_DEMO.md) |
| Experimental RSE Framework | [Framework](../framework/README.md) · [ADR](ADR-INDEPENDENT-LS-FRAMEWORK.md) · [Assurance](../framework/docs/ASSURANCE.md) · [Contract Challenge](../framework/docs/CONTRACT_CHALLENGE.md) |
| Experimental Research Workflows | [Independent package](../workflows/README.rst) · [Independent CI](../.github/workflows/life-science-research-workflows.yml) |

## Operations, governance and external interoperability

| Task | Owning guide |
| --- | --- |
| Native production and continuity | [Production Operations](PRODUCTION_OPERATIONS.md) · [Historical field audit](NATIVE_CONTINUITY_FIELD_AUDIT.md) |
| Daily independent checks | [Daily Self-Check](DAILY_SELF_CHECK.md) · [Institutional](../checks/institutional/README.md) · [Project](../checks/project/README.md) |
| Maintenance, review and publication | [Maintenance](MAINTENANCE.md) · [Markdown inventory](../evidence/profiles/docs.json) · [Documentation contract](../tests/test_repository_experience.py) |
| External standards and registration objects | [Standards](STANDARDS.md) · [Interoperability Review](INTEROPERABILITY_REVIEW.md) |
| Optional human/Agent contributions | [Agent Collaboration](AGENT_COLLABORATION.md) · [Cohort Research Case](AGENT_CLUSTER_RESEARCH_CASE.md) · [Decision Ledger](AGENT_REVIEW_DECISIONS.md) |
| Original attributed observations | [Clinder](CLINDER_OBSERVATIONS.md) · [Qi](QI_OBSERVATIONS.md), not current implementation claims |

## Current observation and historical registers

The 2026-12-02 [main snapshot 65d78185](https://github.com/lostlight530/life-science-ecosystem-lab/commit/65d78185d96eab321694bb935ad40761a6960c55) includes merged PR #103 and #104. The [Dec 2 classification overlay](taxonomy/README.md#2026-12-02--independent-research-development-overlay) preserves the Dec 1 historical baseline. The new package and separate CI are development objects; eight native acceptance events/receipts and seven archived candidates through Nov 30 remain unchanged. No scientific finding is inferred.

| Evidence surface | Canonical register |
| --- | --- |
| Original first-day reconstruction | [Repository History](REPOSITORY_HISTORY_AND_PROVENANCE.md) |
| Original-ID and file lifecycle registers | [Taxonomy](taxonomy/README.md) · [Correction Register](taxonomy/CORRECTION_REGISTER_2026-11-03.md) |
| Dated Git/PR/Actions observations, period closure, negative evidence | [Provenance registry](provenance/README.md) |
| Dec 1 independent audit and Artifact correction | [Dec 1 audit](provenance/README.md#december-1--origin-to-current-governance-artifact-visibility-correction-and-independent-replay) |
| Nov 15 census and reusable failures | [Full History Classification](taxonomy/FULL_HISTORY_CLASSIFICATION_2026-11-15.md) · [Failure Atlas](lessons/2026-11-15-generalizable-research-software-failure-catalog.md) |
| Remaining limitations | [Open Claim Register](CLAIM_VERIFICATION_GAPS.md) |

Use the taxonomy/provenance registers for individual dated reports and machine witnesses, not repeated copies of the same navigation here. PR #77 merged the failure atlas; PR #78 closed without merge. Older observations retain original source cutoffs and authority.

## Document lifecycle and navigation

| Surface | Lifecycle and authority |
| --- | --- |
| Current software, methods and operations | Owning guides above; revise with actual implementation and scope |
| External standards | [Standards](STANDARDS.md), [Interoperability](INTEROPERABILITY_REVIEW.md), [dated metadata review](../metadata/standards-status.json); official publishers own specifications |
| Field cases and attributed observations | Retain original time, authorship, evidence and nonclaims; add clarification rather than replace history |
| Historical machine evidence | [Provenance registry](provenance/README.md) and [Taxonomy](taxonomy/README.md); preserve immutable paths and original cutoffs |
| Reusable failure lessons | [Failure atlas](lessons/2026-11-15-generalizable-research-software-failure-catalog.md), [schedule observability](lessons/2026-11-23-schedule-time-observability.md), [acceptance versus discovery](lessons/2026-11-24-acceptance-is-not-discovery.md) |

The Dec 2 source snapshot above remains a dated observation. New periodic audit evidence must identify its own cutoff, preserve prior records, and be separately indexed when appropriate. Do not relocate frozen evidence or manufacture a new report merely to change its date.

## Contribution and support

[Repository README](../README.md) · [Contribution guide](../CONTRIBUTING.md) · [Issue forms](../.github/ISSUE_TEMPLATE/) · [Security](../SECURITY.md) · [Changelog](../CHANGELOG.md)

**权责边界 / Authority:** Only guarded native Knowledge acceptance can persist `data/`. Independent Tools, Framework, experimental Workflows and Agent proposals cannot confer scientific or external registry acceptance. No new report is required for an unchanged observation.
