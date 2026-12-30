# Life Science Knowledge Workflow — Portable CWL Replay

[Reproduction tutorial](../../docs/GETTING_STARTED.md) · [Verification results](../../docs/VERIFYING_RESULTS.md)

**Primary research artifact:** `knowledge.json` — a deterministic, source-cited map of what approved GitHub documentation actually states about life-science workflow registration, monitoring/testing, and reproducible research-object metadata

**Separate assurance asset:** the GitHub Evidence Tool aggregates immutable source snapshots and validates candidate bundles; Knowledge also validates its input candidate internally. Neither computational interface establishes scientific truth or authorizes a native production write

## Reproducible computational workflow (CWL v1.2)

```sh
python -m pip install -e .
python -m pip install cwltool
cwltool --no-container .github/knowledge/main.cwl .github/knowledge/test/workflow-job.yml
```

The frozen CWL defines four observable steps: `aggregate` supplies its candidate to both `validate` and `extract_knowledge`; `verify_knowledge` consumes that candidate and the extracted Knowledge. The separate validation report is a workflow output, not an input dependency of extraction. The Knowledge builder itself validates the candidate before extraction in [knowledge.py](../runtime/life_science_ecosystem_lab/knowledge.py). Do not describe this dataflow as a guaranteed four-step serial schedule; a successful whole workflow must retain both validation reports.

The declared CWL inputs are `records` (GitHub snapshots with commit and blob identities) and `topics` (reviewed research taxonomy). The independently installed Python distribution is an execution prerequisite, not a CWL input. Outputs include the verifiable `knowledge.json`, candidate evidence, and both validation reports. All output identities are deterministic for unchanged content and profiles

The committed `.github/knowledge/test/workflow-job.yml` is **synthetic**, allowing fully offline reproducibility and regression testing. Its dummy Git SHAs demonstrate the data contract, not a real observation; the actual source adapter is tested independently. To work with verified current GitHub sources, first run:

```sh
ls-evidence collect --sources evidence/profiles/sources.json --output build/records.json --diagnostics-output build/source-diagnostics.json
ls-evidence aggregate --input build/records.json --topics evidence/profiles/topics.json --diagnostics build/source-diagnostics.json --output build/candidate.json
ls-evidence validate --bundle build/candidate.json
PYTHONPATH=.github/runtime:. python -m life_science_ecosystem_lab knowledge build --candidate build/candidate.json --topics evidence/profiles/topics.json --output build/knowledge.json
PYTHONPATH=.github/runtime:. python -m life_science_ecosystem_lab knowledge verify --candidate build/candidate.json --topics evidence/profiles/topics.json --knowledge build/knowledge.json
```

The portable CWL has only records and topics inputs, not a source-diagnostics input or accepted-state gate. For a live read-only observation preserve the diagnostics file as shown above; without it the aggregation defaults to an empty diagnostic list, which is not proof that all selected sources were available. Nonempty diagnostics passed to aggregation mark the candidate `projection_eligible=false`.

The GitHub Actions **Life Science Knowledge Workflow — Native Lifecycle** carries out live observation, uploads independently verifiable artifacts, and performs guarded automatic persistence on its scheduled runs when the verified semantic delta is meaningful. Explicit `workflow_dispatch persist=true` is also supported on `main`; other manual runs remain read-only. Both paths enforce branch-head world-line and data-only write checks

`ro-crate-metadata.json` documents the main workflow, four CWL steps, Bioschemas FormalParameter inputs/outputs, testing suite and GitHub Actions test resource. `python .github/scripts/build_rocrate.py build/life-science-knowledge.crate.zip` builds a reproducible inspection crate. Package structure does not itself prove external registration; current records are maintained in [standards status](../../docs/STANDARDS.md)

**LifeMonitor GitHub App:** the repository-scoped [`lifemonitor.yaml`](../../lifemonitor.yaml) uses the documented root filename and keeps repository issue checks enabled. It omits `push` and `public` overrides, leaving branch/tag selection, registry updates and visibility to account-level settings. This configuration remains separate from the WTROC enrollment recorded in [standards status](../../docs/STANDARDS.md)
