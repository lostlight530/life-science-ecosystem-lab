"""Contract, data-quality and boundary tests for independently callable Bio Tool."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from bio_tool.cli import main
from bio_tool.protein import analyze_fasta, analyze_pdb

ROOT = Path(__file__).resolve().parents[1]


def ca(chain: str, res: str, n: int, alt: str = " ") -> str:
    return f"ATOM   {n:4d}   CA{alt}{res:3s} {chain}{n:4d}    {float(n):8.3f}{1.:8.3f}{2.:8.3f}{1.:6.2f}{20.:6.2f}           C\n"


class BioToolTests(unittest.TestCase):
    def test_real_sequence_processing_and_digest_determinism(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample.fasta"
            path.write_bytes(b">sample two words\r\nACDE\r\nFGXX\r\n>second\r\nMKLL\r\n")
            a = analyze_fasta(path)
            self.assertEqual(a, analyze_fasta(path))
            self.assertEqual(a["source_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
            self.assertEqual(a["record_count"], 2)
            self.assertEqual(a["residue_count"], 12)
            self.assertEqual(a["records"][0]["counts"]["X"], 2)
            self.assertEqual(a["status"], "WARN_UNCERTAIN_RESIDUES")
            self.assertEqual(a["records"][0]["uncertain_positions"], [7, 8])
            output = Path(temp) / "report.json"
            self.assertEqual(main(["protein-fasta", "--input", str(path), "--output", str(output)]), 0)
            self.assertEqual(json.loads(output.read_text()), a)

    def test_invalid_fasta_rejected_without_output(self):
        for value in ("ACD", ">a\n", ">a\nACD*\n", ">a\nACD\n>a\nPEP\n",
                      ">a\nAC2\n", ">a\nACD\n>b\n"):
            with self.subTest(value=value), tempfile.TemporaryDirectory() as temp:
                path = Path(temp) / "bad.fa"
                path.write_text(value)
                target = Path(temp) / "failed.json"
                self.assertEqual(main(["protein-fasta", "--input", str(path), "--output", str(target)]), 2)
                self.assertFalse(target.exists())

    def test_pdb_first_model_ca_counts_and_unknown_residue(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "coordinates.pdb"
            path.write_text("MODEL        1\n" + ca("A", "ALA", 1) + ca("A", "CYS", 2) +
                            ca("B", "MSE", 1) + "ENDMDL\nMODEL        2\n" + ca("A","ALA",3) + "ENDMDL\n")
            report = analyze_pdb(path)
            self.assertEqual(report["observed_ca_count"], 3)
            self.assertEqual(report["chain_count"], 2)
            self.assertEqual(report["chains"][0]["observed_ca_residues"], 2)
            self.assertEqual(report["chains"][1]["nonstandard_residues"], 1)
            self.assertIn("NONSTANDARD_RESIDUE", report["warnings"])
            self.assertEqual(report["model_scope"], "first model only")

    def test_pdb_residue_number_integer_identity(self):
        # Fixed-column synthetic controls, not a biological reference.
        def site(number, residue="ALA", insertion=" ", chain="A"):
            line = ca(chain, residue, 1)
            return line[:22] + f"{number:>4}" + insertion + line[27:]

        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "identity.pdb"
            for label, raw, count, status in (
                ("alias", site("1") + site("0001"), 1, "WARN"),
                ("negative", site("-1"), 1, "PASS"),
                ("insertion", site("1") + site("0001", insertion="A"), 2, "PASS"),
                ("chain", site("1") + site("0001", chain="B"), 2, "PASS"),
                ("duplicate", site("1") * 2, 1, "WARN"),
                ("distinct", site("1") + site("2", "GLY"), 2, "PASS"),
            ):
                with self.subTest(label=label):
                    path.write_text(raw, encoding="utf-8")
                    result = analyze_pdb(path)
                    self.assertEqual(result["observed_ca_count"], count)
                    self.assertEqual(result["status"], status)
                    self.assertEqual(result["warnings"], ["DUPLICATE_CA"] if status == "WARN" else [])
            for label, raw, error in (
                ("conflict", site("1") + site("0001", "GLY"), "contradictory"),
                ("double-minus", site("--1"), "malformed PDB residue number"),
                ("unicode-digit", site("\u00b2"), "malformed PDB residue number"),
            ):
                with self.subTest(label=label):
                    path.write_text(raw, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, error):
                        analyze_pdb(path)

    def test_pdb_raw_residue_name_conflict_before_unknown_mapping(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "raw-name.pdb"
            for raw, count, warnings in (
                (ca("A", "MSE", 1) * 2, 1, ["NONSTANDARD_RESIDUE", "DUPLICATE_CA"]),
                (ca("A", "MSE", 1) + ca("A", "SEC", 2), 2, ["NONSTANDARD_RESIDUE"]),
            ):
                path.write_text(raw)
                report = analyze_pdb(path)
                self.assertEqual(report["observed_ca_count"], count)
                self.assertEqual(report["warnings"], warnings)
                self.assertEqual(report["chains"][0]["residue_codes"], {"X": count})
            path.write_text(ca("A", "MSE", 1) + ca("A", "SEC", 1))
            with self.assertRaisesRegex(ValueError, "contradictory CA residue records"):
                analyze_pdb(path)
            target = Path(temp) / "rejected.json"
            self.assertEqual(main(["protein-pdb", "--input", str(path), "--output", str(target)]), 2)
            self.assertFalse(target.exists())

    def test_pdb_first_model_framing_rejects_ambiguous_coordinate_population(self):
        model = "MODEL        1\n"
        second = "MODEL        2\n"
        end = "ENDMDL\n"
        first_atom = ca("A", "ALA", 1)
        other_atom = ca("A", "GLY", 2)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "framing.pdb"
            # Implicit single-model files and a framed first model remain valid.
            for value in (first_atom, model + first_atom + end + second + other_atom + end):
                path.write_text(value)
                result = analyze_pdb(path)
                self.assertEqual(result["observed_ca_count"], 1)
                self.assertEqual(result["status"], "PASS")
            for name, value in (
                ("missing end", model + first_atom),
                ("nested model", model + first_atom + second + other_atom + end),
                ("unmatched end", first_atom + end),
                ("implicit before explicit", first_atom + model + other_atom + end),
            ):
                with self.subTest(name=name):
                    path.write_text(value)
                    with self.assertRaisesRegex(ValueError, "PDB model framing"):
                        analyze_pdb(path)
                    target = Path(temp) / "rejected.json"
                    self.assertEqual(main(["protein-pdb", "--input", str(path), "--output", str(target)]), 2)
                    self.assertFalse(target.exists())

    def test_pdb_bad_ca_and_binary_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad.pdb"
            path.write_bytes(b"ATOM   1   CA\n")
            with self.assertRaisesRegex(ValueError, "malformed"):
                analyze_pdb(path)
            path.write_bytes(b"\x00binary")
            with self.assertRaisesRegex(ValueError, "binary"):
                analyze_pdb(path)

    def test_standalone_tool_does_not_require_workflow_or_evidence_runtime(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample.fa"
            path.write_text(">protein\nACDEFGHIK\n")
            out = Path(temp) / "record.json"
            self.assertEqual(main(["protein-fasta", "--input", str(path), "--output", str(out)]), 0)
            self.assertEqual(json.loads(out.read_text())["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
