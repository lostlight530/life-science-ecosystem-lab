"""Independent Protein report acceptance contract; does not reimplement the Tool."""
import argparse
import hashlib
import json
from pathlib import Path
import re

_AA=set("ACDEFGHIKLMNPQRSTVWY")
_UNCERTAIN=set("BXZJUO")
_SHA=re.compile("[a-f0-9]{64}")


def _unique(pairs):
    result={}
    for k,v in pairs:
        if k in result:
            raise ValueError("duplicate key")
        result[k]=v
    return result


def _invalid(x):
    raise ValueError("nonfinite JSON value")


def _integer(x,minimum=0):
    return type(x) is int and x>=minimum


def _counts(values,allowed):
    if not isinstance(values,dict) or not values or any(k not in allowed or not _integer(v,1) for k,v in values.items()):
        raise ValueError("invalid residue inventory")
    return values


def _digest(value):
    return isinstance(value,str) and _SHA.fullmatch(value) is not None


def assess_protein(input_bytes,report_bytes):
    result={"kind":"LS_PROTEIN_DOMAIN_CONTRACT","schema_version":"0.1.0","status":"FAIL",
            "scientific_acceptance":"NOT_ASSESSED","production_authority":"NONE"}
    try:
        if not isinstance(input_bytes,bytes) or not 0<len(input_bytes)<=8_000_000 or not isinstance(report_bytes,bytes) or len(report_bytes)>4_000_000:
            raise ValueError("bounded input or report required")
        r=json.loads(report_bytes.decode("utf-8"),object_pairs_hook=_unique,parse_constant=_invalid)
        digest=hashlib.sha256(input_bytes).hexdigest()
        if not isinstance(r,dict) or r.get("schema_version")!="1.0.0" or r.get("source_sha256")!=digest:
            raise ValueError("report input identity mismatch")
        if r.get("kind")=="PROTEIN_FASTA_COMPOSITION_AUDIT":
            if set(r)!={"schema_version","kind","source_sha256","record_count","residue_count","records","status","scope","not_verified"} or r["scope"]!="Protein FASTA parsing and residue composition only" or set(r["not_verified"])!={"sequence biological identity","sequence accuracy against external databases","protein function","protein structure"}:
                raise ValueError("FASTA scope or nonclaims altered")
            rows=r["records"];key="id"
            if not isinstance(rows,list) or not 1<=len(rows)<=2000 or type(r["record_count"]) is not int or r["record_count"]!=len(rows):
                raise ValueError("FASTA record count")
            total=0;warn=False
            for row in rows:
                if not isinstance(row,dict) or set(row)!={"id","length","sequence_sha256","canonical_residues","uncertain_residues","counts","uncertain_positions","uncertain_positions_truncated"} or not _digest(row["sequence_sha256"]):
                    raise ValueError("FASTA row shape")
                counts=_counts(row["counts"],_AA|_UNCERTAIN)
                length=sum(counts.values());uncertain=sum(v for k,v in counts.items() if k in _UNCERTAIN)
                if not all(_integer(row[x]) for x in ("length","canonical_residues","uncertain_residues")) or (row["length"],row["canonical_residues"],row["uncertain_residues"])!=(length,length-uncertain,uncertain):
                    raise ValueError("FASTA residue totals")
                pos=row["uncertain_positions"]
                if not isinstance(pos,list) or any(not _integer(x,1) or x>length for x in pos) or len(pos)!=min(uncertain,100) or pos!=sorted(set(pos)) or row["uncertain_positions_truncated"] is not (uncertain>100):
                    raise ValueError("FASTA uncertainty inventory")
                total+=length;warn=warn or uncertain>0
            if not _integer(r["residue_count"],1) or r["residue_count"]!=total or total>1_000_000 or r["status"]!=("WARN_UNCERTAIN_RESIDUES" if warn else "PASS"):
                raise ValueError("FASTA totals or state")
        elif r.get("kind")=="PROTEIN_PDB_CA_AUDIT":
            if set(r)!={"schema_version","kind","source_sha256","model_scope","chain_count","observed_ca_count","chains","status","warnings","not_verified"} or r["model_scope"]!="first model only" or set(r["not_verified"])!={"full protein sequence","missing residues or coordinate completeness","chemical correctness","steric validity","structural quality or fold accuracy"}:
                raise ValueError("PDB scope or nonclaims altered")
            rows=r["chains"];key="chain"
            if not isinstance(rows,list) or not 1<=len(rows)<=64 or type(r["chain_count"]) is not int or r["chain_count"]!=len(rows):
                raise ValueError("PDB chain count")
            warnings=r["warnings"]
            if not isinstance(warnings,list) or len(warnings)!=len(set(warnings)) or not set(warnings)<={"NONSTANDARD_RESIDUE","DUPLICATE_CA"}:
                raise ValueError("invalid PDB warnings")
            total=0;nonstandard=0
            for row in rows:
                if not isinstance(row,dict) or set(row)!={"chain","observed_ca_residues","observed_sequence_sha256","nonstandard_residues","residue_codes"} or not _digest(row["observed_sequence_sha256"]):
                    raise ValueError("PDB row shape")
                counts=_counts(row["residue_codes"],_AA|{"X"})
                if not _integer(row["observed_ca_residues"],1) or not _integer(row["nonstandard_residues"]) or row["observed_ca_residues"]!=sum(counts.values()) or row["nonstandard_residues"]!=counts.get("X",0):
                    raise ValueError("PDB chain totals")
                total+=row["observed_ca_residues"];nonstandard+=row["nonstandard_residues"]
            warn=bool(warnings)
            if not _integer(r["observed_ca_count"],1) or r["observed_ca_count"]!=total or total>1_000_000 or r["status"]!=("WARN" if warn else "PASS") or bool(nonstandard)!=("NONSTANDARD_RESIDUE" in warnings):
                raise ValueError("PDB totals or state")
        else:
            raise ValueError("unknown Protein report kind")
        ids=[row[key] for row in rows]
        if any(not isinstance(x,str) or not x for x in ids) or len(ids)!=len(set(ids)):
            raise ValueError("duplicate/invalid identifiers")
        result.update(status="INDETERMINATE" if warn else "PASS",input_sha256=digest,
                      report_sha256=hashlib.sha256(report_bytes).hexdigest(),report_kind=r["kind"],
                      reason="report identity and internal count contract; no sequence/structure scientific verification")
    except (ValueError,UnicodeError,KeyError,TypeError,RecursionError) as exc:
        result["reason"]=str(exc)
    return result


def main(argv):
    p=argparse.ArgumentParser(prog="ls-framework assess-protein")
    p.add_argument("--input",required=True,type=Path)
    p.add_argument("--report",required=True,type=Path)
    p.add_argument("--require-pass",action="store_true")
    a=p.parse_args(argv)
    try:
        with a.input.open("rb") as inp,a.report.open("rb") as rep:
            result=assess_protein(inp.read(8_000_001),rep.read(4_000_001))
    except OSError:
        result={"kind":"LS_PROTEIN_DOMAIN_CONTRACT","schema_version":"0.1.0","status":"FAIL","scientific_acceptance":"NOT_ASSESSED","production_authority":"NONE","reason":"input read failed"}
    print(json.dumps(result,sort_keys=True,ensure_ascii=True,allow_nan=False))
    return 1 if result["status"]=="FAIL" else (2 if a.require_pass and result["status"]!="PASS" else 0)
