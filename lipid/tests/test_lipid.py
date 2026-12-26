import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from ls_lipid.contract import audit_annotation, audit_document, InputError
from ls_lipid.workflow import run_workflow, rse_bundle
from ls_lipid.cli import review

def record(annotation, level=None, identity="r1"):
    return {"id": identity, "annotation": annotation, "claimed_level": level,
            "source_ref": "synthetic:test"}

def doc(*records):
    return json.dumps({"schema_version": "0.1.0", "dataset_id": "test",
                       "source_kind": "SYNTHETIC", "records": records}).encode()

class LipidTests(unittest.TestCase):
    def test_sum_does_not_invent_chains(self):
        r = audit_annotation(record("TG 52:2", "SUM_COMPOSITION"))
        self.assertEqual((r["status"],r["carbon_count"],r["double_bond_count"]), ("CONSISTENT",52,2))
        self.assertEqual(r["chains"], [])
        self.assertEqual(r["notation_level"],"SUM_COMPOSITION")
        self.assertFalse(r["scientific_identity_verified"])

    def test_overclaim_is_not_valid(self):
        self.assertEqual(audit_annotation(record("TG 52:2","SN_POSITION"))["status"], "INCONSISTENT")
        self.assertEqual(audit_annotation(record("TG 52:2","FULL_STRUCTURE"))["status"], "INCONSISTENT")

    def test_chain_levels_remain_distinct(self):
        a=audit_annotation(record("TG 16:0_18:1_18:1","MOLECULAR_SPECIES"))
        b=audit_annotation(record("TG 16:0/18:1/18:1","SN_POSITION"))
        self.assertEqual((a["carbon_count"],a["double_bond_count"]), (52,2))
        self.assertEqual(a["notation_level"], "MOLECULAR_SPECIES")
        self.assertEqual(b["notation_level"], "SN_POSITION")
        self.assertNotEqual(a["chains"], [])
        self.assertFalse(a["positions_declared"])
        self.assertTrue(b["positions_declared"])

    def test_details_not_full_structure(self):
        a=audit_annotation(record("TG 16:0/18:1(9Z)/18:1(11E)","SN_POSITION"))
        self.assertEqual(a["status"], "CONSISTENT")
        self.assertTrue(a["double_bond_details_complete"])
        self.assertEqual(a["chains"][1]["double_bonds"],[{"position":9,"geometry":"Z"}])
        self.assertFalse(a["scientific_identity_verified"])
        self.assertEqual(audit_annotation(record("TG 16:0/18:1(9Z)/18:1(11E)","FULL_STRUCTURE"))["status"],"UNRESOLVED")

    def test_fatty_acid_and_partial_detail(self):
        a=audit_annotation(record("FA 18:2(9Z,12Z)","SUM_COMPOSITION"))
        self.assertEqual(a["double_bond_count"],2)
        self.assertTrue(a["double_bond_details_complete"])
        self.assertEqual(audit_annotation(record("FA 18:2(9Z)"))["status"],"INCONSISTENT")
        self.assertEqual(audit_annotation(record("FA 18:1(18Z)"))["status"],"INCONSISTENT")

    def test_unsupported_and_invalid_distinguished(self):
        for name in ("TG O-52:2","PC 34:1","TG 16:0/18:1/18:1 [iso6]"):
            self.assertEqual(audit_annotation(record(name))["status"],"UNSUPPORTED")
        for name in ("TG 2:2","TG 16:0/18:1","TG 16:0_18:1/18:1","FA 18:20","FA 18:1(9Z,9Z)"):
            self.assertEqual(audit_annotation(record(name))["status"],"INCONSISTENT")

    def test_unknown_claim_and_duplicate_ids(self):
        self.assertEqual(audit_annotation(record("TG 52:2"))["status"],"UNRESOLVED")
        with self.assertRaises(InputError):
            audit_document(doc(record("TG 52:2"),record("FA 18:1")))
        with self.assertRaises(InputError):
            audit_document(b'{"schema_version":"0.1.0","schema_version":"0.1.0"}')

    def test_workflow_exact_pin_and_replay(self):
        data=doc(record("TG 52:2","SUM_COMPOSITION"),record("TG 52:2","SN_POSITION","r2"),record("PC 34:1",None,"r3"))
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"input.json";p.write_bytes(data)
            digest=hashlib.sha256(data).hexdigest()
            a=run_workflow(p,digest)
            self.assertEqual(a,run_workflow(p,digest))
            self.assertEqual(a["execution_status"],"SUCCEEDED")
            self.assertEqual(a["audit"]["counts"],{"CONSISTENT":1,"INCONSISTENT":1,"UNRESOLVED":0,"UNSUPPORTED":1})
            self.assertEqual(a["scientific_acceptance"],"NOT_ASSESSED")
            with self.assertRaises(InputError):
                run_workflow(p,"0"*64)
            report=Path(d)/"report.json"; report.write_text(json.dumps(a))
            b=rse_bundle(p,report,digest)
            self.assertEqual(b["kind"],"LS_RSE_INTEROP_BUNDLE")
            self.assertEqual(b["assets"][0]["sha256"],digest)
            self.assertEqual(b["assets"][1]["sha256"],hashlib.sha256(report.read_bytes()).hexdigest())
            report.write_text("{}")
            with self.assertRaises(InputError):
                rse_bundle(p,report,digest)

    def test_tui_read_only_and_output_escaped(self):
        data = doc(record("TG 52:2","SUM_COMPOSITION"))
        report=audit_document(data)
        out=io.StringIO()
        review(report, io.StringIO("1\nq\n"),out)
        self.assertIn("SUM_COMPOSITION", out.getvalue())
        self.assertIn("NOT_ASSESSED", out.getvalue())
        self.assertEqual(report, audit_document(data))

    def test_public_reference_examples_pin_and_collision(self):
        p = Path(__file__).resolve().parents[1] / "fixtures/reference-examples.json"
        expected = "fcb7491956f83fc06d18ada6dc5eb99f2a734e66abf418127e98997e04a9299d"
        report = run_workflow(p, expected)["audit"]
        self.assertEqual(report["source_kind"], "REFERENCE_EXAMPLES")
        self.assertEqual(report["record_count"],7)
        self.assertEqual(report["counts"]["CONSISTENT"],7)
        a,b=report["results"][1],report["results"][3]
        self.assertEqual((a["carbon_count"],a["double_bond_count"]), (52,2))
        self.assertEqual((b["carbon_count"],b["double_bond_count"]), (52,2))
        self.assertNotEqual(a["chains"],b["chains"])
        self.assertFalse(any(r["scientific_identity_verified"] for r in report["results"]))

    def test_reference_rights_notice_matches_fixture(self):
        p=Path(__file__).resolve().parents[1] / "fixtures/reference-examples.json"
        notice=json.loads(p.with_suffix(".license.json").read_text(encoding="utf-8"))
        self.assertEqual(notice["fixture_sha256"],hashlib.sha256(p.read_bytes()).hexdigest())
        self.assertEqual(notice["license"],"CC-BY-4.0")
        self.assertEqual(set(notice["source_records"]),{r["source_ref"] for r in json.loads(p.read_bytes())["records"]})
        self.assertEqual(notice["provider_terms"],"https://www.lipidmaps.org/terms-of-use")
