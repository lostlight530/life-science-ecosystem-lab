"""Exact reviewed independent workflow additions; no broad path exemption."""

REVIEWED_WORKFLOW_PATHS = frozenset([
    "workflows/README.rst",
    "workflows/pyproject.toml",
    "workflows/src/ls_research_workflows/__init__.py",
    "workflows/src/ls_research_workflows/cli.py",
    "workflows/src/ls_research_workflows/evidence_digest.py",
    "workflows/src/ls_research_workflows/origin.py",
    "workflows/src/ls_research_workflows/pipeline.py",
    "workflows/src/ls_research_workflows/protein_quality.py",
    "workflows/src/ls_research_workflows/record_integrity.py",
    "workflows/src/ls_research_workflows/software_contract.py",
    "workflows/tests/test_protein_file_quality.py"
])
