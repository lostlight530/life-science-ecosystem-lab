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

    def test_rehashed_literal_sum_mismatch_is_rejected(self):
        raw,r=inputs()
        r["results"][0]["carbon_count"]=53
        self.assertEqual(assess_lipid(raw,json.dumps(r).encode())["status"],"FAIL")

    def test_same_total_different_chain_composition_is_rejected(self):
        raw,r=inputs("MOLECULAR_SPECIES")
        d=json.loads(raw)
        name="TG 16:1_16:1_20:0"
        d["records"][0]["annotation"]=name
        raw=json.dumps(d).encode()
        r["input_sha256"]=hashlib.sha256(raw).hexdigest()
        row=r["results"][0]
        row.update(annotation=name,notation_level="MOLECULAR_SPECIES",double_bond_details_complete=False,
                   chains=[{"carbon_count":16,"double_bond_count":0,"double_bonds":[]},
                           {"carbon_count":16,"double_bond_count":0,"double_bonds":[]},
                           {"carbon_count":20,"double_bond_count":2,"double_bonds":[]}])
        self.assertEqual(assess_lipid(raw,json.dumps(r).encode())["status"],"FAIL")
        row["chains"]=[{"carbon_count":16,"double_bond_count":1,"double_bonds":[]},
                       {"carbon_count":16,"double_bond_count":1,"double_bonds":[]},
                       {"carbon_count":20,"double_bond_count":0,"double_bonds":[]}]
        self.assertEqual(assess_lipid(raw,json.dumps(r).encode())["status"],"PASS")

    def test_geometry_projection_mismatch_is_rejected(self):
        raw,r=inputs("SUM_COMPOSITION")
        d=json.loads(raw)
        name="FA 18:1(9Z)"
        d["records"][0]["annotation"]=name
        raw=json.dumps(d).encode()
        r["input_sha256"]=hashlib.sha256(raw).hexdigest()
        row=r["results"][0]
        row.update(annotation=name,lipid_class="FA",carbon_count=18,double_bond_count=1,
                   chains=[{"carbon_count":18,"double_bond_count":1,"double_bonds":[{"position":9,"geometry":"E"}]}],
                   double_bond_details_complete=True)
        self.assertEqual(assess_lipid(raw,json.dumps(r).encode())["status"],"FAIL")
        row["chains"][0]["double_bonds"][0]["geometry"]="Z"
        self.assertEqual(assess_lipid(raw,json.dumps(r).encode())["status"],"PASS")
