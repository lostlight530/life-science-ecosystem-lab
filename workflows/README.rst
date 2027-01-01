LS independent scientific workflows
===================================

Experimental development, not a new institutional registration, native production
writer or replacement for the established Knowledge Workflow. This package is an
independently installable workflow collection, not three new Tools.

First executable workflow: protein file quality
----------------------------------------------

A bounded, offline pipeline for one explicitly selected protein FASTA or PDB file.
It pins the input SHA-256, runs the existing protein composition/first-model CA
algorithm on temporary copied bytes, verifies the reported source digest, and
assesses the declared source-to-report lineage using the existing RSE contract.
Input quality, engineering assessment and scientific acceptance remain separate.
Warnings are retained. Neither the protein file nor its coordinates/sequence is
published by this workflow; the report can contain FASTA record identifiers.

Install in an isolated Python environment::

    python -m pip install --no-deps -e ./workflows
    ls-research-workflow protein-file-quality --format fasta --input INPUT --sha256 EXPECTED_SHA256
    python -m unittest discover -s workflows/tests -v

Use an independently pinned expected digest (for a local replay, compute it
before execution). The CLI writes JSON to stdout, never to native data/.
Only temporary local files are used for staging; input is limited to 2 MB to
match the RSE reference check. No network, GitHub credentials, Agents, native
scheduler or existing LS distributions are required after installation.

Source and authority
--------------------

Four byte-identical source snapshots from the established system are renamed
inside this package. Their original paths, base commit and Git blob identities
are recorded in origin.py; runtime verifies their identities and reports code
SHA-256 values. These are fixed reference implementations, not separately
maintained new tool identities. Updating a snapshot requires an explicit new
pin and replay. Original software retains ownership of its live interfaces.

The workflow uses the LS eight-stage methodology: DEFINE bounded file quality,
PIN input and implementation, QUALIFY format and size, EXECUTE on staged bytes,
EVALUATE source binding and software lineage, AUDIT deterministic report,
REVIEW separately by humans, REPLAY with identical pinned inputs. Software
PASS is not scientific truth, external source authenticity, independent
execution attestation, protein structure prediction or biological validation.

No native workflow, root distribution, accepted data, existing registry,
historical evidence, or scheduled job is replaced or reconfigured. The separate
GitHub Actions definition life-science-research-workflows.yml defines two
independent jobs, each with Linux/Python 3.11 and Windows/Python 3.12 matrix
entries. The original independent-research-workflows job installs only this
workflow package; the separate independent-lipid-domain job installs the
existing root, Framework and Research Workflows distributions and tests their
domain interfaces and offline composition. Neither result is part of the native
aggregate verdict. The root production suite checks namespace hygiene, not
experimental computational correctness. The reviewed path grammar in
tests/reviewed_workflow_paths.py permits ordinary package modules, unit tests,
component-local RST documentation and JSON schemas without per-file historic
ledger edits. It rejects unclassified paths and non-regular Git entries. A
different file role or component requires an explicit policy change. This is
classification, not scientific acceptance or automatic approval. The original
frozen ledgers are unchanged.

Pinned PDB identity limitation (2026-12-14)
------------------------------------------

The fixed protein_quality.py reference predates the live Bio Tool's integer
resSeq correction. In the older reference, textual aliases such as 1 and 0001
can count twice, and malformed repeated minus signs or Unicode digits can pass.
This is a source-version limitation, not a workflow acceptance claim. See
../docs/lessons/2026-12-14-pdb-residue-identity-before-aggregation.md.
The four original source pins are unchanged; a future reference upgrade must
explicitly repin and replay rather than silently overwrite the old implementation.

Second domain: lipid annotation quality (offline)
-------------------------------------------------

The Research Workflows distribution remains a general collection. Preserve
the original protein-file-quality implementation and its four reference
pins without modification. The new lipid-annotation-quality command composes
the existing Bio Tool and Framework domain-contract CLI explicitly in the
same local Python environment, verifies an expected input SHA-256 and
expected Tool-method digest, executes on temporary input bytes, records the
actual output and contract state, and optionally emits a general RSE
bundle through lipid-rse-bundle. A rejected domain contract is distinct from
failed execution. The domain computation and contract are owned by their
respective general software categories, with no fourth package, live Python
imports between peers, native data writes, external service or new schedule.

See ../lipid/README.rst for fixed reference inputs and executable commands;
the historical standalone prototype is retained at the old exact commit
from PR #165. No external registry or prior release is expanded.

Current acceptance note
~~~~~~~~~~~~~~~~~~~~~~~

A Lipid workflow's Tool method SHA-256 identifies the calculation and
terminal adapter in Bio Tool. Framework domain assessment is separately
executed and its result binds the exact report bytes; a Framework-only
contract correction must not silently repin the unchanged Tool. The
independent test validates the two domains' actual local execution,
preserving wrong-method pin, post-bundle report-byte tampering, overclaimed
domain and uncertainty states. The bundle producer compares decoded report
content to replay; its new report asset digest binds the exact supplied
bytes. This is distinct from checking a previously pinned bundle. The original Protein workflow still uses its pinned
reference implementation and does not require the other two LS packages.

Directory ownership
-------------------

The src/ls_research_workflows/ directory contains installed orchestration code
and four reference implementations bound by origin.py. The tests/ directory
contains component replay and domain-composition regression, not accepted
production state. Fixed original source snapshots are intentional inside
the independent package; the live Bio Tool and Framework keep their owners.
Review a source pin or interface change explicitly rather than synchronizing
fixed references merely because a live upstream file changed.
