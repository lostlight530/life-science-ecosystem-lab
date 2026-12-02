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
historical evidence, or scheduled job is replaced or reconfigured. New
standalone tests are intentionally not discovered by the established root
production suite. Repository-wide historical path checks admit only the
explicitly reviewed new paths; the original frozen ledgers are unchanged.
