"""Lipid-domain report contract; no dependency on Bio Tool or general-engine changes."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

_LEVEL = {"SUM_COMPOSITION":0,"MOLECULAR_SPECIES":1,"SN_POSITION":2}
_STATUS = {"CONSISTENT","INCONSISTENT","UNRESOLVED","UNSUPPORTED"}
_SHA = re.compile(r"[a-f0-9]{64}")
_INPUT_FIELDS = {"id","annotation","claimed_level","source_ref"}
_DERIVED_FIELDS = {"lipid_class","notation_level","carbon_count","double_bond_count","chains","positions_declared",
                   "double_bond_details_complete","scientific_identity_verified","status","reason"}


def _pairs(pairs):
    result={}
    for k,v in pairs:
        if k in result:
            raise ValueError("duplicate JSON key")
        result[k]=v
    return result


def _constant(x):
    raise ValueError("non-finite JSON constant")


def _load(raw,limit):
    if not isinstance(raw,bytes) or len(raw)>limit:
        raise ValueError("invalid bounded bytes")
    return json.loads(raw.decode("utf-8"),object_pairs_hook=_pairs,parse_constant=_constant)


def _strict_int(x):
    return type(x) is int and x>=0


_LITERAL_CHAIN = re.compile(r"([1-9][0-9]{0,2}):([0-9]{1,3})(?:\(([1-9][0-9]{0,2}[EZ](?:,[1-9][0-9]{0,2}[EZ])*)\))?", re.ASCII)


def _literal_projection(annotation):
    """Independent bounded notation-to-report oracle, not chemical identification."""
    cls, separator, body = annotation.partition(" ")
    if not separator or cls not in {"FA", "TG"} or not body or ("_" in body and "/" in body):
        raise ValueError("literal annotation outside supported FA/TG subset")
    sep = "/" if "/" in body else "_" if "_" in body else None
    parts = body.split(sep) if sep else [body]
    if sep and (cls != "TG" or len(parts) != 3):
        raise ValueError("literal chain count")
    chains = []
    for part in parts:
        match = _LITERAL_CHAIN.fullmatch(part)
        if match is None:
            raise ValueError("literal chain syntax not supported")
        carbon, double_bonds = int(match.group(1)), int(match.group(2))
        if carbon < 2 or double_bonds >= carbon - 1:
            raise ValueError("literal count range")
        details = [] if not match.group(3) else [
            {"position": int(x[:-1]), "geometry": x[-1]} for x in match.group(3).split(",")]
        positions = [x["position"] for x in details]
        if positions and (len(positions) != double_bonds or positions != sorted(set(positions))
                          or any(p < 2 or p >= carbon for p in positions)):
            raise ValueError("literal double-bond detail")
        chains.append({"carbon_count": carbon, "double_bond_count": double_bonds, "double_bonds": details})
    carbon = sum(c["carbon_count"] for c in chains)
    double_bonds = sum(c["double_bond_count"] for c in chains)
    if cls == "TG" and not sep:
        if carbon < 6 or double_bonds > carbon - 6 or chains[0]["double_bonds"]:
            raise ValueError("literal TG sum range")
        chains = []
        complete = None
    else:
        complete = all(len(c["double_bonds"]) == c["double_bond_count"] for c in chains)
    return {"lipid_class": cls,
            "notation_level": "SN_POSITION" if sep == "/" else "MOLECULAR_SPECIES" if sep else "SUM_COMPOSITION",
            "carbon_count": carbon, "double_bond_count": double_bonds, "chains": chains,
            "positions_declared": sep == "/", "double_bond_details_complete": complete}


def assess_lipid(input_bytes,report_bytes):
    """Independently inspect identity, typed result claims and declared acceptance limits."""
    result={"kind":"LS_LIPID_DOMAIN_CONTRACT","schema_version":"0.1.0","status":"FAIL",
            "scientific_acceptance":"NOT_ASSESSED","production_authority":"NONE"}
    try:
        data=_load(input_bytes,2_000_000)
        report=_load(report_bytes,4_000_000)
        if not isinstance(data,dict) or set(data)!={"schema_version","dataset_id","source_kind","records"}:
            raise ValueError("input envelope")
        records=data["records"]
        if not isinstance(records,list) or not 1<=len(records)<=1000:
            raise ValueError("record bound")
        if data["schema_version"]!="0.1.0" or data["source_kind"] not in ("SYNTHETIC","REFERENCE_EXAMPLES","DECLARED_DATASET"):
            raise ValueError("input schema or source kind")
        if not isinstance(report,dict) or set(report)!={"kind","schema_version","dataset_id","source_kind","input_sha256","method","record_count","counts","results","scientific_acceptance","production_authority"}:
            raise ValueError("report envelope")
        if report["kind"]!="LS_LIPID_ANNOTATION_AUDIT" or report["schema_version"]!="0.1.0":
            raise ValueError("report schema")
        if report["dataset_id"]!=data["dataset_id"] or report["source_kind"]!=data["source_kind"] or report["input_sha256"]!=hashlib.sha256(input_bytes).hexdigest():
            raise ValueError("input identity mismatch")
        method=report["method"]
        if not isinstance(method,dict) or set(method)!={"id","version","sha256"} or method["id"]!="lipid-identity-audit" or method["version"]!="0.1.0" or not isinstance(method["sha256"],str) or not _SHA.fullmatch(method["sha256"]):
            raise ValueError("method declaration")
        if report["scientific_acceptance"]!="NOT_ASSESSED" or report["production_authority"]!="NONE":
            raise ValueError("authority overclaim")
        rows=report["results"]
        if not isinstance(rows,list) or type(report["record_count"]) is not int or len(rows)!=len(records) or len(rows)!=report["record_count"]:
            raise ValueError("row count")
        seen=set()
        for original,row in zip(records,rows):
            if not isinstance(original,dict) or set(original)!=_INPUT_FIELDS or not isinstance(row,dict) or set(row)!=_INPUT_FIELDS|_DERIVED_FIELDS:
                raise ValueError("row shape")
            if any(original[x]!=row[x] for x in _INPUT_FIELDS) or not isinstance(original["id"],str) or not original["id"] or original["id"] in seen:
                raise ValueError("row identity or duplicate")
            if any(not isinstance(original[k],str) or not original[k].strip() or not original[k].isprintable() for k in ("annotation","source_ref")):
                raise ValueError("invalid declared annotation/source")
            seen.add(original["id"])
            status=row["status"]
            if status not in _STATUS or row["scientific_identity_verified"] is not False or type(row["positions_declared"]) is not bool or (row["double_bond_details_complete"] is not None and type(row["double_bond_details_complete"]) is not bool):
                raise ValueError("row state or scientific claim")
            if not isinstance(row["reason"],str) or not row["reason"] or not isinstance(row["chains"],list):
                raise ValueError("row detail")
            level=row["notation_level"]
            if level is not None and level not in _LEVEL:
                raise ValueError("unknown notation level")
            claim=original["claimed_level"]
            if claim is not None and claim not in {*_LEVEL,"FULL_STRUCTURE"}:
                raise ValueError("unknown declared level")
            if status in {"CONSISTENT","UNRESOLVED"} and level is None:
                raise ValueError("unresolved/consistent report missing notation")
            if status=="CONSISTENT" and (claim not in _LEVEL or _LEVEL[claim]>_LEVEL[level]):
                raise ValueError("unsupported claim promoted")
            if status in {"CONSISTENT","UNRESOLVED"}:
                expected = _literal_projection(original["annotation"])
                if any(row[key] != value for key, value in expected.items()):
                    raise ValueError("literal annotation projection mismatch")
            if status=="CONSISTENT" or level is not None:
                if not _strict_int(row["carbon_count"]) or not _strict_int(row["double_bond_count"]) or row["carbon_count"]<2:
                    raise ValueError("invalid totals")
                if row["lipid_class"] not in {"FA","TG"}:
                    raise ValueError("unsupported class promoted")
                chains=row["chains"]
                if row["lipid_class"]=="TG" and level=="SUM_COMPOSITION" and chains:
                    raise ValueError("sum composition invented chains")
                if level in {"MOLECULAR_SPECIES","SN_POSITION"} and (row["lipid_class"]!="TG" or len(chains)!=3):
                    raise ValueError("chain-level report incomplete")
                if row["positions_declared"]!=(level=="SN_POSITION"):
                    raise ValueError("positional claim mismatch")
                for chain in chains:
                    if not isinstance(chain,dict) or set(chain)!={"carbon_count","double_bond_count","double_bonds"} or not _strict_int(chain["carbon_count"]) or not _strict_int(chain["double_bond_count"]) or not isinstance(chain["double_bonds"],list):
                        raise ValueError("chain detail")
                    positions=set()
                    for detail in chain["double_bonds"]:
                        if not isinstance(detail,dict) or set(detail)!={"position","geometry"} or not _strict_int(detail["position"]) or detail["geometry"] not in {"E","Z"} or detail["position"] in positions or not 2<=detail["position"]<chain["carbon_count"]:
                            raise ValueError("double bond detail")
                        positions.add(detail["position"])
                    if positions and len(positions)!=chain["double_bond_count"]:
                        raise ValueError("double bond count mismatch")
                if chains and (sum(c["carbon_count"] for c in chains)!=row["carbon_count"] or sum(c["double_bond_count"] for c in chains)!=row["double_bond_count"]):
                    raise ValueError("chain totals mismatch")
        actual={k:Counter(r["status"] for r in rows)[k] for k in sorted(_STATUS)}
        counts=report["counts"]
        if not isinstance(counts,dict) or set(counts)!=_STATUS or any(type(v) is not int for v in counts.values()) or counts!=actual:
            raise ValueError("status counts mismatch")
        result.update(status="FAIL" if actual["INCONSISTENT"] else ("INDETERMINATE" if actual["UNRESOLVED"] or actual["UNSUPPORTED"] else "PASS"),
                      input_sha256=hashlib.sha256(input_bytes).hexdigest(),report_sha256=hashlib.sha256(report_bytes).hexdigest(),counts=actual,
                      method=method,record_count=len(rows),reason="domain report contract, not scientific identity")
    except (UnicodeError,ValueError,TypeError,KeyError,RecursionError) as exc:
        result["reason"]=str(exc)
    return result


def main(argv):
    import argparse
    p=argparse.ArgumentParser(prog="ls-framework assess-lipid")
    p.add_argument("--input",required=True,type=Path)
    p.add_argument("--report",required=True,type=Path)
    p.add_argument("--require-pass",action="store_true")
    a=p.parse_args(argv)
    try:
        with a.input.open("rb") as inp, a.report.open("rb") as rep:
            result=assess_lipid(inp.read(2_000_001),rep.read(4_000_001))
    except OSError:
        result={"kind":"LS_LIPID_DOMAIN_CONTRACT","schema_version":"0.1.0","status":"FAIL","scientific_acceptance":"NOT_ASSESSED","production_authority":"NONE","reason":"input read failed"}
    print(json.dumps(result,sort_keys=True,ensure_ascii=True,allow_nan=False))
    return 1 if result["status"]=="FAIL" else (2 if a.require_pass and result["status"]!="PASS" else 0)
