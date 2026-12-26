"""Reviewed namespace contract for independent workflow and lipid-domain development.

This classifies paths, not scientific claims or source admission. The eleven
bootstrap files and the separate CI definition remain required. The grammar is
deliberately narrow; new component types require an explicit policy change.
"""
import re

RESEARCH_WORKFLOW_CI = ".github/workflows/life-science-research-workflows.yml"

BOOTSTRAP_PATHS = frozenset({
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
    "workflows/tests/test_protein_file_quality.py",
})

_SOURCE = re.compile(
    r"workflows/src/ls_research_workflows/(?:[a-z][a-z0-9_]*/)*"
    r"(?:[a-z][a-z0-9_]*|__init__)\.py"
)
_TEST = re.compile(r"workflows/tests/test_[a-z][a-z0-9_]*\.py")
_DOC = re.compile(r"workflows/docs/[a-z][a-z0-9_-]*\.rst")
_SCHEMA = re.compile(r"workflows/schemas/[a-z][a-z0-9_.-]*\.json")


_LIPID_PATHS = frozenset({
    "lipid/README.rst", "lipid/pyproject.toml",
    "lipid/fixtures/reference-examples.json", "lipid/fixtures/reference-examples.license.json",
})
_LIPID_SOURCE = re.compile(r"lipid/src/ls_lipid/(?:[a-z][a-z0-9_]*|__init__)\.py")
_LIPID_TEST = re.compile(r"lipid/tests/test_[a-z][a-z0-9_]*\.py")


def research_workflow_role(path: str) -> str | None:
    if path in _LIPID_PATHS or _LIPID_SOURCE.fullmatch(path) or _LIPID_TEST.fullmatch(path):
        return "INDEPENDENT_LIPID_DOMAIN"
    if path == RESEARCH_WORKFLOW_CI:
        return "INDEPENDENT_RESEARCH_AUTOMATION"
    if path in {"workflows/README.rst", "workflows/pyproject.toml"} or any(
        pattern.fullmatch(path) for pattern in (_SOURCE, _TEST, _DOC, _SCHEMA)
    ):
        return "INDEPENDENT_RESEARCH_WORKFLOW"
    return None


def reviewed_workflow_paths(tracked) -> frozenset[str]:
    return frozenset(path for path in tracked if research_workflow_role(path))
