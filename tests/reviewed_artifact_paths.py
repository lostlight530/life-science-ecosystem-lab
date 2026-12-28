"""Reviewed live namespace for the standalone historical Actions artifact archive."""
from functools import lru_cache
import json
from pathlib import Path
import re

_CATALOG = re.compile(
    r"catalog/(?:run-history|daily-continuity|asset-verification|"
    r"ci-diagnostics|portable-packages|historical-not-visible|"
    r"member-sets|payload-identities)-[0-9]{2}\.jsonl"
)
_REPORT = re.compile(r"reports/report-bodies-[0-9]{2}\.jsonl")

@lru_cache(maxsize=None)
def archive_paths(root: Path) -> frozenset[str]:
    archive = root / "artifacts"
    if not archive.exists():
        return frozenset()
    manifest = json.loads((archive / "manifest.json").read_text(encoding="utf-8"))
    if manifest["schema_version"] != "1.0":
        raise ValueError("Unreviewed artifact archive schema")
    paths = set(manifest["files"])
    if not all(_CATALOG.fullmatch(path) or _REPORT.fullmatch(path) for path in paths):
        raise ValueError("Unreviewed artifact archive path")
    return frozenset({"artifacts/README.md", "artifacts/manifest.json", "artifacts/verify.py"} |
                     {"artifacts/" + path for path in paths})

_RESEARCH_PATHS = frozenset({
    "artifact-research/README.md", "artifact-research/research-index.json",
    "artifact-research/core-research.md", "artifact-research/longitudinal-observation.md",
    "artifact-research/engineering-diagnostics.md", "artifact-research/reproducible-software.md",
})

def artifact_role(path: str, root: Path) -> str | None:
    if path in _RESEARCH_PATHS and (root / "artifact-research").is_dir():
        return "DERIVED_ARTIFACT_RESEARCH"
    if path.startswith("artifacts/") and path in archive_paths(root):
        return "HISTORICAL_ACTION_ARTIFACT_ARCHIVE"
    return None

def reviewed_artifact_paths(tracked, root: Path) -> frozenset[str]:
    return frozenset(path for path in tracked if artifact_role(path, root))
