"""Derived artifact research must remain separate from its source archive."""
import collections
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def rows(pattern):
    return [json.loads(line) for p in sorted((ROOT / "artifacts").glob(pattern))
            for line in p.read_text(encoding="utf-8").splitlines() if line]

class ArtifactResearchTests(unittest.TestCase):
    def test_complete_exclusive_content_roles_and_fixed_source(self):
        index = json.loads((ROOT / "artifact-research/research-index.json").read_text(encoding="utf-8"))
        source = ROOT / "artifacts/manifest.json"
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), index["source_archive_manifest_sha256"])
        raw = rows("catalog/payload-identities-*.jsonl")
        identities = {r["sha256"]: r for r in raw}
        self.assertEqual(len(identities), len(raw))
        all_ids = []
        for group, data in index["groups"].items():
            group_ids = []
            for name, role in data["roles"].items():
                ids = role["source_payload_sha256"]
                self.assertEqual(len(ids), role["objects"])
                self.assertEqual(sum(identities[k]["bytes"] for k in ids), role["bytes"])
                self.assertEqual(sum(identities[k]["public_body"] == "EXACT_UTF8" for k in ids),
                                 role["archived_report_bodies"])
                group_ids.extend(ids)
            self.assertEqual(len(group_ids), data["objects"])
            self.assertEqual(sum(identities[k]["bytes"] for k in group_ids), data["bytes"])
            all_ids.extend(group_ids)
        self.assertEqual(len(all_ids), len(set(all_ids)))
        self.assertEqual(set(all_ids), set(identities))
        self.assertEqual(index["object_count"], len(raw))
        self.assertEqual(index["unique_bytes"], sum(r["bytes"] for r in raw))
        self.assertEqual({g: v["objects"] for g, v in index["groups"].items()},
                         {"core": 30, "diagnostics": 82, "longitudinal": 260, "software": 115})
        self.assertFalse(index["raw_payloads_republished"])
        self.assertEqual(index["groups"]["software"]["roles"]["python-source"]["objects"], 48)

    def test_public_report_statistics_are_independently_recomputable(self):
        index = json.loads((ROOT / "artifact-research/research-index.json").read_text(encoding="utf-8"))
        stats = index["derived_observations"]
        reports = [json.loads(r["text"]) for r in rows("reports/report-bodies-*.jsonl")]
        i = [r for r in reports if r.get("kind") == "INSTITUTIONAL_PUBLIC_DEFAULTS_SELF_CHECK"]
        e = [r for r in reports if r.get("kind") == "PROJECT_CUSTOM_DAILY_EXECUTION"]
        f = [r for r in reports if r.get("kind") == "PROJECT_CUSTOM_SELF_CHECK"]
        q = [r for r in reports if r.get("kind") == "RESEARCH_KNOWLEDGE_QUALITY_AUDIT"]
        self.assertEqual((len(i), len(e), len(f), len(q)), (86, 86, 86, 11))
        outcome = collections.Counter(c["observation"]["result"] for r in i for c in r["checks"])
        self.assertEqual(outcome, stats["institutional"]["checkOutcome"])
        self.assertEqual(sum(outcome.values()) - outcome["NOT_RUN_OFFLINE"], 174)
        self.assertEqual(outcome["HTTP_RESPONSE"] + outcome["HTTP_REDIRECT"], 160)
        self.assertEqual(collections.Counter(r["event"] for r in e), stats["execution"]["event"])
        self.assertEqual(len({r["run_id"] for r in e}), 86)
        self.assertEqual(collections.Counter(c["outcome"] for r in e for c in r["checks"]), {"PASS": 946})
        self.assertEqual(collections.Counter(c["status"] for r in f for c in r["checks"]), {"PRESENT": 5496})
        self.assertEqual(collections.Counter(r["label_evaluation"]["status"] for r in q), {"NO_HUMAN_LABELS": 11})

if __name__ == "__main__":
    unittest.main()
