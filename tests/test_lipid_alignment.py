import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from bio_tool.cli import main
from bio_tool.lipid import audit_annotation, audit_document, InputError, method_identity

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "bio_tool/fixtures/lipid/reference-examples.json"

def record(annotation, level=None):
    return {"id":"r1","annotation":annotation,"claimed_level":level,"source_ref":"synthetic:test"}

class LipidAlignmentTests(unittest.TestCase):
    def test_new_tool_entry_and_method(self):
        out=io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["lipid-audit","--input",str(FIXTURE)]),0)
        report=json.loads(out.getvalue())
        self.assertEqual(report["counts"]["CONSISTENT"],7)
        self.assertEqual(report["method"],method_identity())
        self.assertEqual(report["scientific_acceptance"],"NOT_ASSESSED")
        self.assertEqual(audit_annotation(record("TG 52:2","SN_POSITION"))["status"],"INCONSISTENT")
        self.assertEqual(audit_annotation(record("TG O-52:2"))["status"],"UNSUPPORTED")
