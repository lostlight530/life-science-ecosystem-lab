import copy
import hashlib
import json
import unittest
from ls_framework.lipid import assess_lipid

def inputs(claim="SUM_COMPOSITION"):
    data={"schema_version":"0.1.0","dataset_id":"sample","source_kind":"SYNTHETIC","records":[
        {"id":"r1","annotation":"TG 52:2","claimed_level":claim,"source_ref":"synthetic:test"}]}
    raw=json.dumps(data).encode()
    row={**data["records"][0],"lipid_class":"TG","notation_level":"SUM_COMPOSITION","carbon_count":52,
         "double_bond_count":2,"chains":[],"positions_declared":False,"double_bond_details_complete":None,
         "scientific_identity_verified":False,"status":"CONSISTENT","reason":"bounded"}
    report={"kind":"LS_LIPID_ANNOTATION_AUDIT","schema_version":"0.1.0","dataset_id":"sample","source_kind":"SYNTHETIC",
            "input_sha256":hashlib.sha256(raw).hexdigest(),"method":{"id":"lipid-identity-audit","version":"0.1.0","sha256":"a"*64},
            "record_count":1,"counts":{"CONSISTENT":1,"INCONSISTENT":0,"UNRESOLVED":0,"UNSUPPORTED":0},
            "results":[row],"scientific_acceptance":"NOT_ASSESSED","production_authority":"NONE"}
    return raw,report

class DomainContract(unittest.TestCase):
    def test_valid_status_and_no_acceptance(self):
        raw,r=inputs()
        a=assess_lipid(raw,json.dumps(r).encode())
        self.assertEqual(a["status"],"PASS")
        self.assertEqual(a["scientific_acceptance"],"NOT_ASSESSED")
    def test_false_claim_does_not_pass(self):
        raw,r=inputs("SN_POSITION")
        self.assertEqual(assess_lipid(raw,json.dumps(r).encode())["status"],"FAIL")
    def test_tampering_rejected(self):
        raw,r=inputs()
        for key,value in [("id","r2"),("scientific_identity_verified",True),("chains",[{}]),("carbon_count",True),("double_bond_details_complete",0)]:
            bad=copy.deepcopy(r);bad["results"][0][key]=value
            self.assertEqual(assess_lipid(raw,json.dumps(bad).encode())["status"],"FAIL")
        r["counts"]["CONSISTENT"]=0
        self.assertEqual(assess_lipid(raw,json.dumps(r).encode())["status"],"FAIL")
    def test_unresolved_not_failure(self):
        raw,r=inputs(None)
        r["results"][0]["status"]="UNRESOLVED"
        r["counts"]["CONSISTENT"]=0;r["counts"]["UNRESOLVED"]=1
        self.assertEqual(assess_lipid(raw,json.dumps(r).encode())["status"],"INDETERMINATE")
