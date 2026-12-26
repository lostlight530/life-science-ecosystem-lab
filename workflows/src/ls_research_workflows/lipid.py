"""Explicit offline composition of the LS Bio Tool and RSE domain contract.

No live Python imports from either peer package, no external platform. The
Protein workflow retains its original independent fixed-reference implementation.
"""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import tempfile

_SHA=re.compile(r"[a-f0-9]{64}")


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _read(path,limit):
    with Path(path).open("rb") as stream:
        raw=stream.read(limit+1)
    if len(raw)>limit:
        raise ValueError("bounded input exceeded")
    return raw


def _pairs(pairs):
    result={}
    for k,v in pairs:
        if k in result:
            raise ValueError("duplicate JSON key")
        result[k]=v
    return result


def _constant(x):
    raise ValueError("nonfinite JSON constant")


def _decode(raw):
    data=json.loads(raw.decode("utf-8"),object_pairs_hook=_pairs,parse_constant=_constant)
    if not isinstance(data,dict):
        raise ValueError("peer response is not an object")
    return data


def _peer(module,args,allowed=(0,)):
    # Fixed module and argument vector; never interpret shell input.
    completed=subprocess.run([sys.executable,"-m",module,*args],capture_output=True,timeout=60,check=False)
    if completed.returncode not in allowed or len(completed.stdout)>4_000_000:
        raise ValueError(f"{module} execution failed ({completed.returncode})")
    return completed.returncode,completed.stdout,_decode(completed.stdout)


def _method():
    p=Path(__file__)
    return {"id":"lipid-annotation-workflow","version":"0.1.0","sha256":_sha(p.read_bytes())}


def lipid_annotation_quality(path,expected_sha256,expected_tool_sha256):
    if any(not isinstance(v,str) or not _SHA.fullmatch(v) for v in (expected_sha256,expected_tool_sha256)):
        raise ValueError("required SHA-256 pin malformed")
    raw=_read(path,2_000_000)
    if _sha(raw)!=expected_sha256:
        raise ValueError("input SHA-256 mismatch")
    _,_,tool_method=_peer("bio_tool.cli",["lipid-method"])
    if tool_method.get("sha256")!=expected_tool_sha256 or tool_method.get("id")!="lipid-identity-audit":
        raise ValueError("tool method SHA-256 mismatch")
    with tempfile.TemporaryDirectory() as d:
        inp=Path(d)/"input.json";out=Path(d)/"audit.json"
        inp.write_bytes(raw)
        _,audit_raw,audit=_peer("bio_tool.cli",["lipid-audit","--input",str(inp)])
        if audit.get("input_sha256")!=expected_sha256 or audit.get("method")!=tool_method:
            raise ValueError("audit provenance mismatch")
        out.write_bytes(audit_raw)
        code,_,contract=_peer("ls_framework.cli",["assess-lipid","--input",str(inp),"--report",str(out),"--require-pass"],allowed=(0,1,2))
        states={0:"PASS",1:"FAIL",2:"INDETERMINATE"}
        if (contract.get("status")!=states[code] or contract.get("input_sha256")!=expected_sha256
                or contract.get("report_sha256")!=_sha(audit_raw) or contract.get("method")!=tool_method):
            raise ValueError("domain contract failed to bind exact report")
        if audit.get("counts")!=contract.get("counts") or contract.get("scientific_acceptance")!="NOT_ASSESSED" or contract.get("production_authority")!="NONE":
            raise ValueError("domain evidence or authority mismatch")
        return {"kind":"LS_LIPID_WORKFLOW_REPORT","schema_version":"0.1.0","execution_status":"SUCCEEDED",
                "method":_method(),"tool_method":tool_method,"audit":audit,"domain_contract":contract,
                "scientific_acceptance":"NOT_ASSESSED","production_authority":"NONE"}


def lipid_rse_bundle(input_path,report_path,input_sha256,tool_sha256):
    inp=Path(input_path).resolve(strict=True);rep=Path(report_path).resolve(strict=True)
    if inp.parent!=rep.parent or inp==rep:
        raise ValueError("distinct input and report files must share root")
    raw=_read(rep,4_000_000)
    expected=lipid_annotation_quality(inp,input_sha256,tool_sha256)
    if _decode(raw)!=expected or json.dumps(_decode(raw),sort_keys=True)!=json.dumps(expected,sort_keys=True):
        raise ValueError("report differs from pinned replay")
    return {"kind":"LS_RSE_INTEROP_BUNDLE","schema_version":"0.1.0","scope":"LIFE_SCIENCES","assets":[
        {"id":"lipid-input","domain":"metabolomics","kind":"lipid-annotation-input","sha256":input_sha256,
         "source":{"id":expected["audit"]["dataset_id"],"version":input_sha256},"path":inp.name},
        {"id":"lipid-report","domain":"metabolomics","kind":"lipid-workflow-report","sha256":_sha(raw),
         "source":{"id":"lipid-annotation-workflow","version":"0.1.0"},"path":rep.name}],
        "steps":[{"id":"lipid-workflow","method":expected["method"],"inputs":["lipid-input"],"outputs":["lipid-report"],
                  "supported_domains":["metabolomics"],"outcome":"SUCCEEDED"}],"claims":[]}
