"""Cross-component acceptance; run explicitly after all three local packages install."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[2]
FIXTURE=ROOT/"bio_tool/fixtures/lipid/reference-examples.json"
PIN="fcb7491956f83fc06d18ada6dc5eb99f2a734e66abf418127e98997e04a9299d"
TOOL_PIN="b1079eeb1d5a73af1147ac2ca51d79f77d78a1082c7a9f840a2006fc3229da27"

def execute(module,*args):
    return subprocess.check_output([sys.executable,"-m",module,*args])

def check():
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)
        inp=root/"input.json";shutil.copyfile(FIXTURE,inp)
        base=["--input",str(inp),"--sha256",PIN,"--tool-sha256",TOOL_PIN]
        module="ls_research_workflows.cli"
        first=execute(module,"lipid-annotation-quality",*base)
        second=execute(module,"lipid-annotation-quality",*base)
        assert first==second
        report=json.loads(first)
        assert report["execution_status"]=="SUCCEEDED"
        assert report["domain_contract"]["status"]=="PASS"
        assert report["audit"]["counts"]["CONSISTENT"]==7
        rep=root/"report.json";rep.write_bytes(first)
        bundle=root/"bundle.json"
        bundle.write_bytes(execute(module,"lipid-rse-bundle",*base,"--report",str(rep)))
        assess=[sys.executable,"-m","ls_framework.cli","assess","--bundle",str(bundle),"--root",str(root),"--require-pass"]
        assert json.loads(subprocess.check_output(assess))["status"]=="PASS"
        rep.write_bytes(first+b" ")
        refused=subprocess.run(assess,capture_output=True)
        assert refused.returncode!=0 and json.loads(refused.stdout)["status"]=="FAIL"
        # Protein contract alignment over actual unchanged Tool outputs, plus existing workflow.
        for fmt,data in (("fasta",b">synthetic\nACD\n"),("pdb",b"ATOM      1  CA  ALA A   1       1.000   2.000   3.000  1.00 20.00           C\nEND\n")):
            protein=root/("protein."+fmt);protein.write_bytes(data)
            report_path=root/("protein-"+fmt+".json")
            execute("bio_tool.cli","protein-"+fmt,"--input",str(protein),"--output",str(report_path))
            contract=json.loads(execute("ls_framework.cli","assess-protein","--input",str(protein),"--report",str(report_path),"--require-pass"))
            assert contract["status"]=="PASS"
            old_workflow=json.loads(execute(module,"protein-file-quality","--format",fmt,"--input",str(protein),"--sha256",hashlib.sha256(data).hexdigest()))
            assert old_workflow["engineering_assessment"]["status"]=="PASS"
        # Correct execution with a deliberately false domain claim must not be scientific acceptance.
        negative=json.loads(inp.read_bytes())
        negative["source_kind"]="SYNTHETIC"
        negative["dataset_id"]="negative-overclaim"
        negative["records"]=[{"id":"test","annotation":"TG 52:2","claimed_level":"SN_POSITION","source_ref":"synthetic:overclaim"}]
        raw=json.dumps(negative).encode()
        inp.write_bytes(raw)
        actual=json.loads(execute(module,"lipid-annotation-quality","--input",str(inp),"--sha256",hashlib.sha256(raw).hexdigest(),"--tool-sha256",TOOL_PIN))
        assert actual["execution_status"]=="SUCCEEDED" and actual["domain_contract"]["status"]=="FAIL" and actual["scientific_acceptance"]=="NOT_ASSESSED"
        bad=subprocess.run([sys.executable,"-m",module,"lipid-annotation-quality","--input",str(inp),"--sha256",hashlib.sha256(raw).hexdigest(),"--tool-sha256","0"*64],capture_output=True)
        assert bad.returncode!=0
        print(json.dumps({"result":"PASS","replay":True,"input_sha256":PIN,"tool_sha256":TOOL_PIN,"report_sha256":hashlib.sha256(first).hexdigest(),"tamper_refused":True,"domain_failure_preserved":True,"wrong_tool_pin_refused":True,"protein_domain_contract_and_existing_workflow":True},sort_keys=True))

if __name__=="__main__":
    check()
