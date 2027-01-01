# Life Science Bio Tool (third independent software asset)

`ls-bio` executes **biological file data processing** rather than repository provenance inspection or document retrieval. It can be run locally without either of the other two repository CLIs, cloud credentials, LLMs, GPUs, or network access.

```sh
python -m pip install --no-deps -e .
ls-bio protein-fasta --input path/to/protein.fasta --output build/protein-fasta-report.json
ls-bio protein-pdb --input path/to/structure.pdb --output build/protein-pdb-report.json
```

### Supported inputs and bounded outputs

- FASTA: actual protein sequence parsing, canonical/uncertain residue composition, distinct first whitespace-delimited header identifiers (not full header descriptions), complete input SHA-256, stable JSON report. Supports standard 20 amino acids and uncertain/rare `B/X/Z/J/U/O` codes, reports noncanonical positions. Rejects gaps, stop symbols and malformed input; this is **not** a multiple-sequence alignment reader.
- PDB: validates finite fixed-width Cartesian coordinate fields of encountered first-model `ATOM` records, including non-C-alpha atoms, before selecting `CA` records with blank or `A` alternate-location labels. The resulting per-chain observed residue inventory is keyed by integer residue number and insertion code, with explicit warnings for unknown three-letter residue names and duplicate selected C-alpha records. Conflicting selected residue names at one numeric position are rejected before unknown names are mapped to X; identical raw names may produce a duplicate warning. Rejects an ambiguous first model boundary (unmatched ENDMDL, a second MODEL before closure, missing ENDMDL, or coordinate records before an explicit MODEL); valid implicit single-model files remain supported, and subsequent models are not examined. It does not audit all atom types, later models or chemical geometry, fold accuracy, full-chain completeness or sequence alignment.
- Both modes limit source input to 8,000,000 bytes; FASTA also limits records to 2,000 and total residues to 1,000,000; PDB limits selected CA records to 1,000,000 and observed chains to 64. Reports exclude full source sequences and atomic coordinates but retain source digests, residue/uncertainty details, FASTA first-token identifiers and PDB chain labels. These identifiers are not independently redacted; use authorized non-sensitive inputs and review reports before sharing.

### Workflow integration and reproducibility

Portable CWL CommandLineTool wrappers are in `.github/bio/protein-fasta.cwl` and `.github/bio/protein-pdb.cwl`. `python -m unittest discover -s tests -v` checks deterministic reports, malformed input rejection, first-model behavior and CLI. The separate `life-science-bio.yml` CI also runs CWL replay. CWL inputs require explicit EDAM format declarations, supplied by `.github/bio/test/fasta-job.yml` and `.github/bio/test/pdb-job.yml`. The optional scheduled or manual pinned-sample job verifies immutable GitHub tree/blob identity before running on external research example files. Only metadata summaries are retained.

### bio.tools / ELIXIR registration

`metadata/biotools-protein-audit.draft.json` is the repository-side descriptor for [`biotools:life-science-protein-file-audit`](https://bio.tools/life-science-protein-file-audit). Both implemented modes use the published EDAM input annotations: Protein sequence (`data_2976`) / FASTA (`format_1929`) for Sequence analysis (`operation_2403`), and Protein structure (`data_1460`) / PDB (`format_1476`) for Protein structure analysis (`operation_2406`). The Proteins topic (`topic_0078`) describes the scope.

On 2026-12-21, [public API readback](https://bio.tools/api/tool/life-science-protein-file-audit?format=json) after the metadata-only update confirmed **Quality control report** (`data_3914`) in **JSON** (`format_3464`) for both outputs of version `0.4.0`. This readback verifies the published fields, not curation approval, OpenEBench evaluation or scientific validity. It does not change the software version or the frozen release.

Public reference: [bio.tools Curators Guide](https://biotools.readthedocs.io/en/latest/curators_guide.html), [biotoolsSchema](https://github.com/bio-tools/biotoolsSchema), [EDAM ontology](https://www.ebi.ac.uk/ols4/ontologies/edam/).

See the [integer identity regression and retained reference comparison](../docs/lessons/2026-12-14-pdb-residue-identity-before-aggregation.md) for the bounded source-level correction. Repeated signs and non-ASCII residue-number digits are rejected.

## Lipid computational domain (experimental current source)

The Bio Tool is the general category; this Protein File Audit page and its
existing bio.tools link continue to identify the original protein object.
Protein report contract review is independently available as `ls-framework assess-protein` without changing the Bio Tool calculations or registered scope. Lipid is a new internally independent computational domain, with bounded
FA/TG annotation semantics in [lipid.py](lipid.py) and the same result through
`ls-bio lipid-audit` and `ls-bio lipid-tui`. `ls-bio lipid-method` reports
the method-byte identity used by the research workflow. No other package,
model, external platform or online request is required for this Tool.
The local reference fixture and its distinct [CC BY 4.0 notice](fixtures/lipid/reference-examples.license.json)
are not experimental measurements or part of the registered Protein object.
See [domain guide](../lipid/README.rst). The legacy FASTA/PDB commands and
published object scope remain unchanged.

### Lipid command results

The [terminal adapter](lipid_cli.py) emits an audit JSON to standard output for `lipid-audit`; `lipid-tui` instead displays counts and rows and allows inspection of the same report by row number until `q` or end of input. The TUI is not a second calculation or a machine-readable report channel and does not mutate the report.

Successful audit/review returns exit code 0 even if individual annotations are inconsistent, unsupported or unresolved. On an input or processing error caught by the adapter, it emits a JSON failure object with `status: FAIL`, an exception-class `error` and `scientific_acceptance: NOT_ASSESSED`, then returns 1. The [existing lipid tests](../tests/test_lipid_tool.py) separately check annotation classifications, read-only review and the fixed reference input identity. Use the independent Framework assessment for contract acceptance rather than assuming that a completed Tool invocation is a scientific pass.

### Domain calculation and contract separation

The software distribution and original Protein registration remain distinct
from current experimental Lipid source additions. Bio Tool computes the
bounded report, while the separate Framework contract can independently
check literal Lipid annotation-to-report projection; it does not certify
molecular identification. The Tool's method pin covers its calculation and
terminal adapter; a Framework-only contract change does not replace that pin.
Use the [domain guide](../lipid/README.rst) for fixture provenance and replay.

## Directory ownership / 目录职责

The installed Tool source lives here; [fixtures/lipid/](fixtures/lipid/) contains fixed attributed composition examples and their license, not new scientific results. The [portable Protein CWL wrappers and test inputs](../.github/bio/) retain their infrastructure owner, while root [tests](../tests/) verify the Tool. [Lipid domain guide](../lipid/README.rst) describes cross-category scope. Keep sample bytes and package paths stable; change them only under their reviewed contract.
