import json
import tempfile
import unittest
from pathlib import Path

from evidence.aggregation import aggregate_evidence
from evidence.models import GitTreeEntry, SourceIdentity
from evidence.normalization import normalize_text_bytes
from evidence.profiles import load_source_registry, load_topic_registry
from evidence.selection import select_paths


class EvidenceTests(unittest.TestCase):
    def test_normalization_is_platform_independent(self):
        self.assertEqual(normalize_text_bytes(b"\xef\xbb\xbfCafe\xcc\x81\r\n"), "Caf\u00e9\n")

    def test_excludes_override_includes(self):
        profile = {
            "include": ["docs/**/*.md", "README.md"],
            "exclude": ["docs/archive/**"],
            "max_bytes": 1000,
        }
        entries = (
            GitTreeEntry("README.md", "a" * 40, 10),
            GitTreeEntry("docs/current/a.md", "b" * 40, 10),
            GitTreeEntry("docs/archive/a.md", "c" * 40, 10),
        )
        self.assertEqual([item.path for item in select_paths(entries, profile)], ["README.md", "docs/current/a.md"])

    def test_registry_rejects_unsafe_path(self):
        value = {
            "schema_version": "1.0.0",
            "registry_id": "test",
            "sources": [{
                "id": "bad",
                "repository": "owner/repo",
                "ref": "main",
                "approved": True,
                "required": True,
                "trust": "primary",
                "include": ["../secret"],
                "exclude": [],
                "max_bytes": 1000,
            }],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sources.json"
            path.write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "safe repository-relative"):
                load_source_registry(path)

    def test_aggregation_is_deterministic_and_explainable(self):
        topics = {
            "schema_version": "1.0.0",
            "registry_id": "topics",
            "topics": [{
                "id": "workflow",
                "aliases": ["workflow", "pipeline"],
                "required_terms": ["research"],
                "excluded_terms": ["marketing"],
                "minimum_matches": 1,
            }],
        }
        records = [{
            "source_id": "s1",
            "repository": "owner/repo",
            "commit": "1" * 40,
            "path": "README.md",
            "blob_sha": "2" * 40,
            "content_sha256": "3" * 64,
            "text": "Research workflow pipeline",
        }]
        first = aggregate_evidence(records, topics, previous=None)
        second = aggregate_evidence(list(reversed(records)), topics, previous=None)
        self.assertEqual(first["output_digest"], second["output_digest"])
        self.assertEqual(first["changes"][0]["kind"], "unknown_baseline")
        self.assertEqual(first["topics"][0]["contributions"][0]["source_id"], "s1")

    def test_source_identity_is_stable(self):
        self.assertEqual(SourceIdentity("owner", "repo", "main").key, "owner/repo@main")

    def test_equal_content_at_new_path_is_classified_as_move(self):
        topics = {"topics": []}
        old = {
            "records": [{"source_id":"s1", "repository":"owner/repo", "path": "old.md", "content_sha256": "3" * 64}],
        }
        records = [{
            "source_id": "s1", "repository": "owner/repo", "commit": "1" * 40,
            "path": "new.md", "blob_sha": "2" * 40, "content_sha256": "3" * 64,
            "text": "same",
        }]
        bundle = aggregate_evidence(records, topics, previous=old)
        self.assertEqual(bundle["changes"], [{"source_id":"s1", "repository":"owner/repo", "from_path": "old.md", "path": "new.md", "kind": "moved"}])



class CandidateIdentityContractTests(unittest.TestCase):
    def test_resealed_candidate_rejects_numeric_identifiers_and_boolean_size(self):
        import copy
        from evidence.aggregation import canonical_bytes
        from evidence.normalization import sha256_bytes
        from evidence.validation import validate_candidate_bundle
        root = Path(__file__).resolve().parents[1]
        records = json.loads((root / "evidence/examples/evidence-records.json").read_text(encoding="utf-8"))
        topics = json.loads((root / "evidence/profiles/topics.json").read_text(encoding="utf-8"))
        # All-digit hexadecimal strings are legitimate; their JSON number forms are not.
        records[0].update(commit="1" * 40, tree_sha="2" * 40, blob_sha="3" * 40)
        base = aggregate_evidence(records, topics)
        self.assertTrue(validate_candidate_bundle(base).valid)
        controls = (
            ("raw_size", True),
            ("commit", int("1" * 40)),
            ("tree_sha", int("2" * 40)),
            ("blob_sha", int("3" * 40)),
        )
        for field, replacement in controls:
            with self.subTest(field=field):
                candidate = copy.deepcopy(base)
                candidate["records"][0][field] = replacement
                candidate["input_digest"] = sha256_bytes(canonical_bytes(candidate["records"]))
                candidate["run_id"] = candidate["input_digest"][:16] + "-" + candidate["profile_digest"][:16]
                candidate["sources"] = [
                    {"source_id": a, "repository": b, "commit": c}
                    for a, b, c in sorted({
                        (str(r["source_id"]), str(r["repository"]), str(r["commit"]))
                        for r in candidate["records"]
                    })
                ]
                candidate.pop("output_digest")
                candidate["output_digest"] = sha256_bytes(canonical_bytes(candidate))
                result = validate_candidate_bundle(candidate)
                self.assertFalse(result.valid)
                self.assertTrue(any("." + field + " " in issue for issue in result.errors), result.errors)
        metadata_records = copy.deepcopy(records)
        metadata_records[0].pop("text")
        metadata_records[0]["content_sha256"] = int("5" * 64)
        result = validate_candidate_bundle(aggregate_evidence(metadata_records, topics))
        self.assertFalse(result.valid)
        self.assertTrue(any(".content_sha256 " in issue for issue in result.errors), result.errors)
        candidate = copy.deepcopy(base)
        candidate.update(profile_digest=int("4" * 64), run_id="invalid-id")
        candidate.pop("output_digest")
        candidate["output_digest"] = sha256_bytes(canonical_bytes(candidate))
        result = validate_candidate_bundle(candidate)
        self.assertFalse(result.valid)
        self.assertTrue(any("profile_digest" in issue for issue in result.errors), result.errors)

    def test_non_object_candidate_returns_controlled_verdict(self):
        from evidence.validation import validate_candidate_bundle
        for value in ([], None, "map"):
            with self.subTest(value=value):
                result = validate_candidate_bundle(value)
                self.assertFalse(result.valid)
                self.assertIn("candidate must be an object", result.errors)

    def test_forged_snapshot_id_rejected_even_with_recalculated_digest(self):
        from evidence.aggregation import canonical_bytes
        from evidence.normalization import sha256_bytes
        from evidence.validation import validate_candidate_bundle
        candidate = aggregate_evidence([], {"topics": []})
        self.assertTrue(validate_candidate_bundle(candidate).valid)
        candidate["run_id"] = "../invalid"
        unsigned = dict(candidate)
        unsigned.pop("output_digest")
        candidate["output_digest"] = sha256_bytes(canonical_bytes(unsigned))
        result = validate_candidate_bundle(candidate)
        self.assertFalse(result.valid)
        self.assertTrue(any("run_id" in issue for issue in result.errors))

if __name__ == "__main__":
    unittest.main()
