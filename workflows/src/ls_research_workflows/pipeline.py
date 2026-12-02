"""Bounded file-quality workflow with independent evidence and contract stages."""
from __future__ import annotations

import re
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

from . import __version__
from .evidence_digest import sha256_bytes
from .origin import verified_sources
from .protein_quality import analyze_fasta, analyze_pdb
from .record_integrity import canonical_json_bytes
from .software_contract import assess, MAX_SOURCE_BYTES

SHA256 = re.compile(r"^[a-f0-9]{64}$")


def protein_file_quality(source: Path, kind: str, expected_sha256: str) -> dict[str, Any]:
    if kind not in {"fasta", "pdb"}:
        raise ValueError("unsupported protein input format")
    if not isinstance(expected_sha256, str) or not SHA256.fullmatch(expected_sha256):
        raise ValueError("expected SHA-256 must be 64 lowercase hexadecimal characters")
    origins = verified_sources()
    source = Path(source)
    if not source.is_file():
        raise ValueError("input must be a regular file")
    with source.open("rb") as handle:
        raw = handle.read(MAX_SOURCE_BYTES + 1)
    if not raw or len(raw) > MAX_SOURCE_BYTES:
        raise ValueError("input must be nonempty and at most 2 MB")
    digest = sha256_bytes(raw)
    if digest != expected_sha256:
        raise ValueError("input SHA-256 mismatch")
    domain = "structural_biology" if kind == "pdb" else "proteomics"
    with TemporaryDirectory(prefix="ls-research-workflow-") as directory:
        root = Path(directory)
        staged = root / ("input." + kind)
        staged.write_bytes(raw)
        report = (analyze_fasta if kind == "fasta" else analyze_pdb)(staged)
        if report.get("source_sha256") != digest:
            raise ValueError("analysis source binding mismatch")
        report_bytes = canonical_json_bytes(report)
        if len(report_bytes) > MAX_SOURCE_BYTES:
            raise ValueError("analysis report exceeds contract byte limit")
        report_path = root / "analysis.json"
        report_path.write_bytes(report_bytes)
        report_digest = sha256_bytes(report_bytes)
        bundle = {
            "kind": "LS_RSE_INTEROP_BUNDLE", "schema_version": "0.1.0",
            "scope": "LIFE_SCIENCES",
            "assets": [
                {"id": "input", "domain": domain, "kind": kind,
                 "sha256": digest, "path": staged.name,
                 "source": {"id": "local-content:" + digest, "version": digest}},
                {"id": "analysis", "domain": domain, "kind": "quality-report",
                 "sha256": report_digest, "path": report_path.name,
                 "source": {"id": "ls-research-workflow:protein-file-quality",
                            "version": __version__}},
            ],
            "steps": [
                {"id": "protein-quality-analysis",
                 "method": {"id": "protein-file-audit", "version": "pinned-0.4.0",
                            "sha256": origins["protein_quality.py"]["sha256"]},
                 "inputs": ["input"], "outputs": ["analysis"],
                 "supported_domains": [domain], "outcome": "SUCCEEDED"},
            ],
            "claims": [],
        }
        engineering = assess(bundle, root)
    if engineering["status"] != "PASS":
        raise ValueError("software-contract assessment did not pass")
    return {
        "kind": "LS_PROTEIN_FILE_QUALITY_WORKFLOW_REPORT",
        "version": __version__, "status": "COMPLETED",
        "input": {"format": kind, "sha256": digest, "bytes": len(raw)},
        "implementations": origins,
        "analysis": report,
        "evidence": {"status": "SOURCE_BYTES_MATCH",
                     "analysis_sha256": report_digest,
                     "canonicalization": "json-sort-keys-utf8-v1"},
        "declared_lineage": bundle,
        "engineering_assessment": engineering,
        "review": "NOT_REVIEWED",
        "scientific_validity": "NOT_ASSESSED",
        "production_authority": "NONE",
    }
