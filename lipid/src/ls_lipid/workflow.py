"""Offline pinned execution; optional envelope for the unchanged LS RSE consumer."""
import hashlib
import json
import re
from pathlib import Path
from .contract import audit_document, InputError, MAX_BYTES, _no_duplicates, _no_constant
from . import __version__


def read_bounded(path, limit=MAX_BYTES):
    with Path(path).open("rb") as stream:
        raw = stream.read(limit + 1)
    if len(raw) > limit:
        raise InputError("file exceeds size limit")
    return raw


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def method_sha256():
    # Fixed file names and lengths prevent ambiguous concatenation.
    root = Path(__file__).parent
    digest = hashlib.sha256()
    for filename in ("__init__.py", "contract.py", "workflow.py"):
        raw = (root / filename).read_bytes()
        digest.update(filename.encode() + b"\0" + str(len(raw)).encode() + b"\0" + raw)
    return digest.hexdigest()


def run_workflow(path, expected_sha256):
    if not isinstance(expected_sha256, str) or not re.fullmatch("[0-9a-f]{64}", expected_sha256):
        raise InputError("expected SHA-256 must be lowercase hex")
    raw = read_bounded(path)
    if _sha(raw) != expected_sha256:
        raise InputError("input SHA-256 mismatch")
    audit = audit_document(raw)
    return {"kind": "LS_LIPID_WORKFLOW_REPORT", "schema_version": "0.1.0",
            "method": {"id": "lipid-identity-audit", "version": __version__, "sha256": method_sha256()},
            "execution_status": "SUCCEEDED", "audit": audit,
            "scientific_acceptance": "NOT_ASSESSED", "production_authority": "NONE"}


def rse_bundle(input_path, report_path, expected_sha256):
    """Construct a declared, local-byte envelope without importing LS Framework."""
    input_path = Path(input_path).resolve(strict=True)
    report_path = Path(report_path).resolve(strict=True)
    if input_path.parent != report_path.parent or input_path == report_path:
        raise InputError("input and report must be distinct files under the same root")
    expected = run_workflow(input_path, expected_sha256)
    raw = read_bounded(report_path, 2 * MAX_BYTES)
    try:
        actual = json.loads(raw.decode("utf-8"), object_pairs_hook=_no_duplicates, parse_constant=_no_constant)
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise InputError("invalid workflow report") from exc
    # Canonical comparison avoids Python equality conflating booleans and numbers.
    if json.dumps(actual, sort_keys=True, allow_nan=False) != json.dumps(expected, sort_keys=True, allow_nan=False):
        raise InputError("report does not match exact workflow replay")
    return {"kind": "LS_RSE_INTEROP_BUNDLE", "schema_version": "0.1.0", "scope": "LIFE_SCIENCES",
            "assets": [
                {"id": "lipid-input", "domain": "metabolomics", "kind": "lipid-annotation-input",
                 "sha256": expected_sha256, "source": {"id": expected["audit"]["dataset_id"], "version": expected_sha256}, "path": input_path.name},
                {"id": "lipid-report", "domain": "metabolomics", "kind": "lipid-audit-report",
                 "sha256": _sha(raw), "source": {"id": "lipid-identity-audit", "version": __version__}, "path": report_path.name}],
            "steps": [{"id": "lipid-audit", "method": expected["method"], "inputs": ["lipid-input"],
                       "outputs": ["lipid-report"], "supported_domains": ["metabolomics"], "outcome": "SUCCEEDED"}],
            "claims": []}
