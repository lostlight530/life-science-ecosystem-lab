"""Live namespace contract, distinct from frozen historical ledgers."""
from pathlib import Path
import subprocess
import unittest

from reviewed_workflow_paths import (
    BOOTSTRAP_PATHS, RESEARCH_WORKFLOW_CI,
    research_workflow_role, reviewed_workflow_paths,
)

ROOT = Path(__file__).resolve().parents[1]


class ResearchWorkflowGovernanceTests(unittest.TestCase):
    def test_extension_is_typed_without_per_file_ledger_edits(self):
        future = {
            "workflows/src/ls_research_workflows/genomics.py",
            "workflows/src/ls_research_workflows/domain/__init__.py",
            "workflows/tests/test_genomics.py",
            "workflows/docs/method.rst",
            "workflows/schemas/result-v1.json",
        }
        self.assertEqual(reviewed_workflow_paths(future), future)
        self.assertTrue(all(research_workflow_role(p) == "INDEPENDENT_RESEARCH_WORKFLOW"
                            for p in future))
        self.assertEqual(research_workflow_role(RESEARCH_WORKFLOW_CI),
                         "INDEPENDENT_RESEARCH_AUTOMATION")

    def test_unknown_or_misplaced_paths_fail_closed(self):
        denied = {
            "workflows/data/current.json", "workflows/.env",
            "workflows/build/report.json", "workflows/README.md",
            "workflows/src/other/cli.py", "workflows/tests/temporary.py",
            "workflows/src/ls_research_workflows/__pycache__/cache.py",
            "workflows/src/ls_research_workflows/../escape.py",
            "workflows/src/ls_research_workflows/a.pyc",
            ".github/workflows/unreviewed.yml", "data/receipts/new.json",
            "evidence/new.py", "bio_tool/new.py",
        }
        self.assertEqual(reviewed_workflow_paths(denied), frozenset())

    def test_lipid_namespace_is_separate_and_bounded(self):
        paths = {"lipid/README.rst", "lipid/pyproject.toml",
                 "lipid/src/ls_lipid/contract.py", "lipid/tests/test_lipid.py",
                 "lipid/fixtures/reference-examples.json"}
        self.assertTrue(all(research_workflow_role(p) == "INDEPENDENT_LIPID_DOMAIN" for p in paths))
        for p in ("lipid/data/current.json", "lipid/.env", "lipid/src/other.py",
                  "lipid/src/ls_lipid/__pycache__/x.pyc", "lipid/fixtures/unknown.json"):
            self.assertIsNone(research_workflow_role(p))
        entries = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=ROOT).decode().split("\0")
        tracked = set()
        for entry in entries:
            if not entry:
                continue
            meta, path = entry.split("\t", 1)
            if path.startswith("lipid/"):
                mode, _, stage = meta.split()
                self.assertEqual((mode, stage), ("100644", "0"), path)
                self.assertEqual(research_workflow_role(path), "INDEPENDENT_LIPID_DOMAIN")
                tracked.add(path)
        self.assertTrue(paths <= tracked)

    def test_live_workflow_files_have_one_role_and_regular_git_modes(self):
        raw = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=ROOT)
        entries = {}
        for entry in raw.decode("utf-8").split("\0"):
            if not entry:
                continue
            metadata, path = entry.split("\t", 1)
            if path.startswith("workflows/") or path == RESEARCH_WORKFLOW_CI:
                mode, _, stage = metadata.split()
                self.assertEqual(stage, "0", path)
                self.assertEqual(mode, "100644", path)
                self.assertNotIn(path, entries)
                entries[path] = mode
        self.assertTrue(BOOTSTRAP_PATHS | {RESEARCH_WORKFLOW_CI} <= entries.keys())
        self.assertEqual(set(entries), reviewed_workflow_paths(entries))


if __name__ == "__main__":
    unittest.main()
