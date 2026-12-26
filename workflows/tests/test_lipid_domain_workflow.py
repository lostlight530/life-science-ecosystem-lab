from pathlib import Path
import tempfile
import unittest
from ls_research_workflows.lipid import lipid_annotation_quality

class LipidWorkflowTests(unittest.TestCase):
    def test_input_pin_checked_before_tool(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"input.json"
            path.write_bytes(b"{}")
            with self.assertRaisesRegex(ValueError,"input SHA"):
                lipid_annotation_quality(path,"0"*64,"a"*64)
    def test_method_pin_format_checked(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"input.json"
            path.write_bytes(b"{}")
            with self.assertRaisesRegex(ValueError,"pin"):
                lipid_annotation_quality(path,"0"*64,"bad")
