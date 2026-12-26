"""Offline replay of the dated docs/Evidence review and living navigation contract."""
import json
import re
import subprocess
import unittest
from datetime import datetime
from pathlib import Path
from statistics import median
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
PROV = ROOT / "docs/provenance"

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def linked_paths(index):
    value = (ROOT / index).read_text(encoding="utf-8")
    paths = set()
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", value):
        target = target.split("#", 1)[0]
        if not target or "://" in target:
            continue
        path = (ROOT / index).parent / target
        if path.resolve().is_relative_to(ROOT):
            paths.add(path.resolve().relative_to(ROOT).as_posix())
    return paths

def exact_delta(old, new):
    if len(old) != len(set(old)) or len(new) != len(set(new)):
        raise ValueError("duplicate population identity")
    return set(new) - set(old), set(old) - set(new)

class DocumentationEvidenceDebtReview(unittest.TestCase):
    def test_live_indexes_cover_tracked_paths(self):
        output = subprocess.check_output(["git", "ls-files", "-z", "--", "docs", "evidence"], cwd=ROOT)
        tracked = set(output.decode().split("\0")) - {""}
        cases = [
            ("docs/README.md", {p for p in tracked if p.startswith("docs/") and p.count("/") == 1 and p.endswith(".md")}),
            ("docs/lessons/README.md", {p for p in tracked if p.startswith("docs/lessons/") and p.endswith(".md")}),
            ("docs/provenance/INDEX.md", {p for p in tracked if p.startswith("docs/provenance/") and p.endswith((".md", ".json"))}),
            ("evidence/README.md", {p for p in tracked if p.startswith("evidence/")}),
        ]
        for index, expected in cases:
            with self.subTest(index=index):
                self.assertFalse((expected - {index}) - linked_paths(index))

    def test_dec26_visible_and_scheduled_census(self):
        d = load("docs/provenance/2026-12-26-native-and-visible-run-census.json")
        prior = load(d["prior_archive"])
        previous = prior["current_visible_run_ids"]
        current = d["current_visible_run_ids"]
        added, removed = exact_delta(previous, current)
        self.assertEqual((len(previous), len(current), len(added)), (1165, 1547, 382))
        self.assertEqual(removed, set(d["prior_ids_missing"]))
        self.assertEqual(added, {r["id"] for r in d["new_visible_rows"]})
        self.assertEqual(sum(d["visible_pages"]), len(current))
        self.assertEqual(Counter(prior["conclusions"]) + Counter(r["conclusion"] for r in d["new_visible_rows"]),
                         Counter(d["counts"]["conclusions"]))
        scheduled = d["scheduled_rows"]
        self.assertEqual(len(scheduled), 157)
        self.assertEqual(len({r["id"] for r in scheduled}), len(scheduled))
        self.assertTrue({r["id"] for r in scheduled} <= set(current))
        jobs = [j for r in scheduled for j in r["jobs"]]
        self.assertEqual(len(jobs), 245)
        self.assertEqual(len({j["id"] for j in jobs}), len(jobs))
        self.assertEqual(Counter(j["conclusion"] for j in jobs), {"success": 245})
        steps = Counter()
        for j in jobs:
            self.assertEqual(sum(j["step_conclusions"].values()), j["step_count"])
            steps.update(j["step_conclusions"])
        self.assertEqual(steps, {"success": 2200, "skipped": 10})
        self.assertEqual(Counter(s["name"] for j in jobs for s in j["nonsuccess_steps"]),
                         {"Preserve bounded diagnostics on validation failure": 10})
        artifacts = [a for r in scheduled for a in r["artifacts"]]
        self.assertEqual(sum(bool(r["artifacts"]) for r in scheduled), 47)
        self.assertEqual(len(artifacts), 78)
        self.assertEqual(len({a["id"] for a in artifacts}), len(artifacts))
        self.assertTrue(all(re.fullmatch(r"sha256:[0-9a-f]{64}", a["digest"]) for a in artifacts))
        self.assertTrue(set(d["historical_negative_ids_not_visible"]).isdisjoint(current))
        with self.assertRaises(ValueError):
            exact_delta(previous, current + [current[0]])

    def test_frozen_source_history_delta(self):
        d = load("docs/provenance/2026-12-05-docs-evidence-source-history.json")
        old = load(d["prior_frozen_archive"])
        prior = old["git"]["commits"]
        rows = prior + d["new_commits"]
        ids = [row["sha"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), d["commit_count"])
        self.assertEqual(sum(d["commit_pages"]), len(ids))
        self.assertEqual({r["sha"] for r in rows if not r["parents"]}, {d["root"]})
        known = set(ids)
        self.assertTrue(all(p in known for r in rows for p in r["parents"]))
        self.assertIn(d["source_main_sha"], known)
        self.assertEqual(d["prior_commit_identity_mismatches"], [])
        self.assertEqual(d["prior_pr_title_or_disposition_mismatches"], [])
        prs = old["pull_requests"]["records"] + d["new_prs"]
        self.assertEqual(sorted(x["number"] for x in prs), list(range(1, d["pr_count"] + 1)))
        self.assertEqual(Counter(x["disposition"] for x in prs), d["pr_disposition"])
        self.assertEqual(d["missing_prior_paths"], [])
        self.assertEqual(d["frozen_mismatches"], [])

    def test_visible_population_and_offsets(self):
        d = load("docs/provenance/2026-12-05-docs-evidence-visible-runs.json")
        prior = load(d["prior_archive"])["actions"]["current_visible_run_ids"]
        current = d["current_visible_run_ids"]
        added, removed = exact_delta(prior, current)
        self.assertEqual(added, {r["id"] for r in d["new_visible_rows"]})
        self.assertEqual(removed, set(d["prior_ids_missing"]))
        self.assertEqual(len(current), d["count"])
        self.assertEqual(sum(d["visible_pages"]), len(current))
        self.assertEqual(sum(d["conclusions"].values()), len(current))
        self.assertEqual(sum(d["events"].values()), len(current))
        scheduled = d["scheduled_rows"]
        self.assertEqual(len(scheduled), d["events"]["schedule"])
        self.assertEqual(len({r["id"] for r in scheduled}), len(scheduled))
        self.assertTrue({r["id"] for r in scheduled} <= set(current))
        self.assertTrue(set(d["known_prior_failure_ids_not_currently_visible"]).isdisjoint(current))
        self.assertTrue(set(d["october_archive_failures_not_visible"]).isdisjoint(current))
        for name, summary in d["schedule_summary"].items():
            offsets = []
            for row in scheduled:
                if row["name"] == name:
                    actual = (datetime.fromisoformat(row["created_at_utc"].replace("Z", "+00:00")) -
                              datetime.fromisoformat(row["nominal_same_shanghai_day_utc"].replace("Z", "+00:00"))).total_seconds()
                    self.assertEqual(actual, row["signed_created_offset_seconds"])
                    offsets.append(actual)
            self.assertEqual((len(offsets), min(offsets), median(offsets), max(offsets)),
                             (summary["count"], summary["min"], summary["median"], summary["max"]))
        with self.assertRaises(ValueError):
            exact_delta(prior, current + [current[0]])
        _, removed_control = exact_delta(prior, [i for i in current if i != prior[0]])
        self.assertIn(prior[0], removed_control)

if __name__ == "__main__":
    unittest.main()
