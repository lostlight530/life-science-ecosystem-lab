"""Independent expected-value and negative controls; no native LS imports."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

from ls_research_workflows.cli import main
from ls_research_workflows.pipeline import protein_file_quality
from ls_research_workflows.origin import verified_sources


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


class ProteinFileQualityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.source = Path(self.tmp.name) / "source"

    def run_bytes(self, raw, kind="fasta"):
        self.source.write_bytes(raw)
        result = protein_file_quality(self.source, kind, digest(raw))
        self.assertEqual(self.source.read_bytes(), raw)
        return result

    def test_source_snapshots(self):
        self.assertEqual(len(verified_sources()), 4)

    def test_fasta_expected_values_and_replay(self):
        raw = b">fixture\nACDX\n"
        first = self.run_bytes(raw)
        second = self.run_bytes(raw)
        self.assertEqual(first, second)
        self.assertEqual(first["analysis"]["residue_count"], 4)
        self.assertEqual(first["analysis"]["records"][0]["uncertain_positions"], [4])
        self.assertEqual(first["analysis"]["status"], "WARN_UNCERTAIN_RESIDUES")
        self.assertEqual(first["engineering_assessment"]["status"], "PASS")
        self.assertEqual(first["engineering_assessment"]["metrics"]["local_bytes_verified"], 2)
        self.assertEqual(first["engineering_assessment"]["metrics"]["declared_cross_domain_steps"], 0)
        expected = json.dumps(first["analysis"], sort_keys=True, separators=(",", ":"),
                              ensure_ascii=False, allow_nan=False).encode("utf-8")
        self.assertEqual(first["evidence"]["analysis_sha256"], digest(expected))
        self.assertEqual(first["scientific_validity"], "NOT_ASSESSED")
        self.assertEqual(first["production_authority"], "NONE")

    def test_pdb_expected_values(self):
        raw = (b"ATOM      1  CA  ALA A   1       0.000   1.000   2.000  1.00 20.00           C\n"
               b"ATOM      2  CA  GLY A   2       1.000   2.000   3.000  1.00 20.00           C\n")
        result = self.run_bytes(raw, "pdb")
        self.assertEqual(result["analysis"]["observed_ca_count"], 2)
        self.assertEqual(result["analysis"]["chain_count"], 1)
        self.assertEqual(result["analysis"]["chains"][0]["residue_codes"], {"A": 1, "G": 1})

    def test_wrong_digest_and_bad_format_rejected(self):
        self.source.write_bytes(b">fixture\nACD\n")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            protein_file_quality(self.source, "fasta", "0" * 64)
        with self.assertRaises(ValueError):
            self.run_bytes(b">fixture\nAC*\n")
        with self.assertRaises(ValueError):
            self.run_bytes(b"not a PDB", "pdb")
        with self.assertRaises(ValueError):
            self.run_bytes(b"x" * 2_000_001)

    def test_cli_failure_no_success_output(self):
        self.source.write_bytes(b">fixture\nACD\n")
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            status = main(["protein-file-quality", "--format", "fasta",
                           "--input", str(self.source), "--sha256", "0" * 64])
        self.assertEqual(status, 1)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(json.loads(err.getvalue())["status"], "FAILED")


if __name__ == "__main__":
    unittest.main()
