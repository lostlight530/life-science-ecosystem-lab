"""Explicit integration check; invoked only after independent packages are installed."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import tempfile

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/reference-examples.json"
PIN = "fcb7491956f83fc06d18ada6dc5eb99f2a734e66abf418127e98997e04a9299d"


def verify_reference():
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        inp = root / "input.json"
        shutil.copyfile(FIXTURE, inp)
        cmd = ["ls-lipid-workflow", "run", "--input", str(inp), "--sha256", PIN]
        first = subprocess.check_output(cmd)
        second = subprocess.check_output(cmd)
        if first != second:
            raise AssertionError("non-deterministic workflow replay")
        report = root / "report.json"
        report.write_bytes(first)
        contract = subprocess.check_output(["ls-lipid-contract", "--input", str(inp), "--require-consistent"])
        if json.loads(contract)["status"] != "PASS":
            raise AssertionError("reference domain contract did not pass")
        bundle = root / "bundle.json"
        bundle.write_bytes(subprocess.check_output(["ls-lipid-workflow", "rse-bundle", "--input", str(inp),
                                                     "--sha256", PIN, "--report", str(report)]))
        assess = ["ls-framework", "assess", "--bundle", str(bundle), "--root", str(root), "--require-pass"]
        result = json.loads(subprocess.check_output(assess))
        if result["status"] != "PASS":
            raise AssertionError("shared RSE software contract did not pass")
        report.write_bytes(first + b" ")
        negative = subprocess.run(assess, stdout=subprocess.PIPE, check=False)
        if negative.returncode == 0 or json.loads(negative.stdout)["status"] != "FAIL":
            raise AssertionError("shared RSE did not catch report byte substitution")
        print(json.dumps({"result": "PASS", "input_sha256": PIN, "report_sha256": hashlib.sha256(first).hexdigest(),
                          "byte_identical_replay": True, "tampered_report_refused": True,
                          "scientific_acceptance": "NOT_ASSESSED"}, sort_keys=True))


if __name__ == "__main__":
    verify_reference()
