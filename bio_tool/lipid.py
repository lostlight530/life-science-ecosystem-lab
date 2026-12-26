"""Bounded FA/TG notation semantics; no molecular identification or inference."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

MAX_BYTES = 2_000_000
MAX_RECORDS = 1000
LEVELS = {"SUM_COMPOSITION": 0, "MOLECULAR_SPECIES": 1, "SN_POSITION": 2}
STATUSES = ("CONSISTENT", "INCONSISTENT", "UNRESOLVED", "UNSUPPORTED")
CHAIN = re.compile(r"([1-9][0-9]{0,2}):([0-9]{1,3})(?:\(([1-9][0-9]{0,2}[EZ](?:,[1-9][0-9]{0,2}[EZ])*)\))?", re.ASCII)
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,95}", re.ASCII)


class InputError(ValueError):
    """Invalid input envelope or failed local evidence qualification."""


def _no_duplicates(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise InputError("duplicate JSON key")
        out[k] = v
    return out


def _no_constant(value):
    raise InputError("nonfinite JSON constant")


def _safe_text(value, limit):
    return isinstance(value, str) and 0 < len(value) <= limit and value == value.strip() and value.isprintable()


def validate_record(record):
    if not isinstance(record, dict) or set(record) != {"id", "annotation", "claimed_level", "source_ref"}:
        raise InputError("invalid record keys")
    if not isinstance(record["id"], str) or not ID.fullmatch(record["id"]):
        raise InputError("invalid record id")
    if not _safe_text(record["annotation"], 200) or not _safe_text(record["source_ref"], 400):
        raise InputError("invalid annotation or source_ref")
    claim = record["claimed_level"]
    if claim is not None and (not isinstance(claim, str) or claim not in {*LEVELS, "FULL_STRUCTURE"}):
        raise InputError("unsupported declared level")


def _chain(text):
    m = CHAIN.fullmatch(text)
    if not m:
        raise InputError("invalid chain syntax")
    c, db = int(m[1]), int(m[2])
    if c < 2 or db >= c-1:
        raise InputError("outside bounded carbon/double-bond range")
    details = [] if not m[3] else [{"position": int(x[:-1]), "geometry": x[-1]} for x in m[3].split(",")]
    if details:
        positions = [x["position"] for x in details]
        if len(details) != db or len(set(positions)) != len(positions) or any(p < 2 or p >= c for p in positions):
            raise InputError("contradictory double-bond details")
        if positions != sorted(positions):
            raise InputError("double-bond positions must be ascending")
    return {"carbon_count": c, "double_bond_count": db, "double_bonds": details}


def audit_annotation(record):
    validate_record(record)
    result = {**record, "lipid_class": None, "notation_level": None,
              "carbon_count": None, "double_bond_count": None, "chains": [],
              "positions_declared": False, "double_bond_details_complete": None,
              "scientific_identity_verified": False, "status": "UNSUPPORTED", "reason": "outside supported FA/TG subset"}
    name = record["annotation"]
    m = re.fullmatch(r"(FA|TG) (.+)", name, re.ASCII)
    if not m:
        return result
    cls, body = m.groups()
    result["lipid_class"] = cls
    # Deliberately abstain on ether/plasmalogen, isotopes, modifications and
    # isomer qualifiers rather than dropping them during normalization.
    if any(x in body for x in ("O-", "P-", "iso", "[", "]", ";", "+", "OH", "d-", "t-")):
        return result
    try:
        if "_" in body and "/" in body:
            raise InputError("mixed chain separators")
        sep = "/" if "/" in body else "_" if "_" in body else None
        if cls == "FA" and sep:
            raise InputError("FA requires one chain notation")
        if cls == "TG" and sep:
            parts = body.split(sep)
            if len(parts) != 3:
                raise InputError("TG requires three chain annotations")
            chains = [_chain(x) for x in parts]
            level = "SN_POSITION" if sep == "/" else "MOLECULAR_SPECIES"
            result.update(chains=chains, positions_declared=(sep == "/"),
                          carbon_count=sum(x["carbon_count"] for x in chains),
                          double_bond_count=sum(x["double_bond_count"] for x in chains),
                          double_bond_details_complete=all(x["double_bond_count"] == len(x["double_bonds"]) for x in chains))
        else:
            chain = _chain(body)
            if cls == "TG" and (chain["carbon_count"] < 6 or chain["double_bond_count"] > chain["carbon_count"] - 6 or chain["double_bonds"]):
                raise InputError("invalid unassigned TG sum")
            level = "SUM_COMPOSITION"
            result.update(carbon_count=chain["carbon_count"], double_bond_count=chain["double_bond_count"])
            if cls == "FA":
                result.update(chains=[chain],
                              double_bond_details_complete=chain["double_bond_count"] == len(chain["double_bonds"]))
        result["notation_level"] = level
        claim = record["claimed_level"]
        if claim is None:
            result.update(status="UNRESOLVED", reason="no claimed evidence level")
        elif claim == "FULL_STRUCTURE":
            result.update(status="UNRESOLVED" if result["double_bond_details_complete"] and level == "SN_POSITION" else "INCONSISTENT",
                          reason="full structure not established by bounded notation")
        elif LEVELS[claim] > LEVELS[level]:
            result.update(status="INCONSISTENT", reason="claimed level exceeds notation")
        else:
            result.update(status="CONSISTENT", reason="declared level within notation; identity not verified")
    except InputError as exc:
        result.update(status="INCONSISTENT", reason=str(exc))
    return result


def audit_document(raw):
    if not isinstance(raw, bytes) or len(raw) > MAX_BYTES:
        raise InputError("input exceeds 2 MB or is not bytes")
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=_no_duplicates, parse_constant=_no_constant)
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise InputError("invalid bounded UTF-8 JSON") from exc
    if not isinstance(data, dict) or set(data) != {"schema_version", "dataset_id", "source_kind", "records"}:
        raise InputError("invalid input envelope keys")
    if data["schema_version"] != "0.1.0" or not isinstance(data["dataset_id"], str) or not ID.fullmatch(data["dataset_id"]):
        raise InputError("invalid schema version or dataset id")
    if data["source_kind"] not in ("SYNTHETIC", "REFERENCE_EXAMPLES", "DECLARED_DATASET"):
        raise InputError("invalid source kind")
    rows = data["records"]
    if not isinstance(rows, list) or not 1 <= len(rows) <= MAX_RECORDS:
        raise InputError("records must contain 1 to 1000 entries")
    results = []
    seen = set()
    for record in rows:
        result = audit_annotation(record)
        if result["id"] in seen:
            raise InputError("duplicate record id")
        seen.add(result["id"])
        results.append(result)
    counts = Counter(x["status"] for x in results)
    return {"kind": "LS_LIPID_ANNOTATION_AUDIT", "schema_version": "0.1.0",
            "dataset_id": data["dataset_id"], "source_kind": data["source_kind"],
            "input_sha256": hashlib.sha256(raw).hexdigest(),
            "method": method_identity(), "record_count": len(results), "counts": {x: counts[x] for x in STATUSES},
            "results": results, "scientific_acceptance": "NOT_ASSESSED", "production_authority": "NONE"}



def method_identity():
    """Hash the implementation and its terminal adapter, not a model or run ID."""
    digest=hashlib.sha256()
    root=Path(__file__).parent
    for name in ("lipid.py","lipid_cli.py"):
        raw=(root/name).read_bytes()
        digest.update(name.encode()+b"\0"+str(len(raw)).encode()+b"\0"+raw)
    return {"id":"lipid-identity-audit","version":"0.1.0","sha256":digest.hexdigest()}


def read_bounded(path):
    with Path(path).open("rb") as stream:
        raw=stream.read(MAX_BYTES+1)
    if len(raw)>MAX_BYTES:
        raise InputError("file exceeds size limit")
    return raw
