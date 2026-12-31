"""Offline validation of the closed historical artifact catalog (standard library only)."""
from pathlib import Path
from collections import Counter
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parent

def require(condition, message):
    if not condition:
        raise ValueError(message)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

def verify_2027():
    """Allow only navigation, or an explicitly reviewed annual evidence continuation."""
    year = ROOT / "2027"
    entries = {p.name for p in year.iterdir()}
    if entries == {"README.md"}:
        require((year / "README.md").is_file(), "Missing 2027 navigation")
        return
    require({"README.md", "manifest.json", "verify.py"} <= entries, "Unreviewed 2027 records")
    manifest = json.loads((year / "manifest.json").read_text(encoding="utf-8"))
    require(manifest["year"] == 2027, "2027 manifest year")
    require(manifest["previous_year_manifest_sha256"] == sha((ROOT / "2026" / "manifest.json").read_bytes()), "2026 continuation identity")
    files = manifest["files"]
    require(isinstance(files, dict) and bool(files), "Missing 2027 evidence inventory")
    require(entries == set(files) | {"README.md", "manifest.json", "verify.py"}, "Unexpected 2027 file")
    for name, expected in files.items():
        path = year / name
        require(path.parent == year and path.is_file() and not path.is_symlink(), "Invalid 2027 evidence path")
        require(path.suffix in {".json", ".jsonl"}, "Unexpected 2027 evidence type")
        raw = path.read_bytes()
        require(len(raw) == expected["bytes"] and sha(raw) == expected["sha256"], "2027 evidence byte identity")
        if name.endswith(".jsonl"):
            require(len([json.loads(line) for line in raw.splitlines()]) == expected["rows"], "2027 evidence row count")
        else:
            json.loads(raw)
    import runpy
    runpy.run_path(str(year / "verify.py"), run_name="__main__")


def verify():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    rows = {}
    for relative, expected in manifest["files"].items():
        path = ROOT / relative
        require(path.resolve().is_relative_to(ROOT), "Path escape")
        raw = path.read_bytes()
        require(len(raw) == expected["bytes"] and sha(raw) == expected["sha256"], f"Catalog bytes changed: {relative}")
        values = [json.loads(line) for line in raw.splitlines()]
        require(len(values) == expected["rows"], f"Row count mismatch: {relative}")
        rows[relative] = values
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p.relative_to(ROOT).parts[0] not in {"2026", "2027"}}
    require(actual == set(rows) | {"README.md", "manifest.json", "verify.py"}, "Unexpected or missing file")
    require(not any(p.lower().endswith((".zip", ".whl")) for p in actual), "Unexpected raw archive")

    def flatten(prefix):
        return [row for path, values in rows.items() if path.startswith(prefix) for row in values]

    def unique(values, key):
        index = {v[key]: v for v in values}
        require(len(index) == len(values), f"Duplicate {key}")
        return index

    runs = unique(flatten("catalog/run-history-"), "id")
    categories = ("daily-continuity", "asset-verification", "ci-diagnostics", "portable-packages")
    artifacts = []
    for category in categories:
        chunk = flatten("catalog/" + category + "-")
        require(len(chunk) == manifest["category_counts"][category], "Category count")
        artifacts.extend(chunk)
    artifacts = unique(artifacts, "id")
    require(len(runs) == manifest["visible_run_count"] and len(artifacts) == manifest["initial_visible_artifact_count"], "Census count")
    require(Counter(r["conclusion"] for r in runs.values()) == manifest["visible_run_conclusions"], "Conclusion count")
    require(Counter(a["recovery"] for a in artifacts.values()) == manifest["artifact_recoveries"], "Recovery count")
    sets = unique(flatten("catalog/member-sets-"), "set_sha256")
    objects = unique(flatten("catalog/payload-identities-"), "sha256")
    bodies = unique(flatten("reports/report-bodies-"), "sha256")
    historical = unique(flatten("catalog/historical-not-visible-"), "artifact_id")
    require(not (set(artifacts) & set(historical)), "Historical and visible IDs overlap")
    require(len(historical) == manifest["historical_reference_only_artifact_ids"], "Historical count")
    require(len(sets) == manifest["distinct_member_sets"], "Member set count")
    require(len(objects) == manifest["unique_nonarchive_payloads"], "Payload count")
    require(sum(v["bytes"] for v in objects.values()) == manifest["unique_nonarchive_payload_bytes"], "Payload size count")
    require(len(bodies) == manifest["public_exact_report_bodies"], "Report body count")
    require(sum(v["bytes"] for v in bodies.values()) == manifest["public_exact_report_bytes"], "Report body size")
    for key, body in bodies.items():
        raw = body["text"].encode("utf-8")
        require(len(raw) == objects[key]["bytes"] == body["bytes"] and sha(raw) == key, "Report body identity")
        require(objects[key]["public_body"] == "EXACT_UTF8", "Body state")
    require(set(bodies) == {key for key, v in objects.items() if v["public_body"] == "EXACT_UTF8"}, "Body reference closure")

    seen_sets, seen_objects = set(), set()
    def expand(key, stack=()):
        require(key not in stack and key in sets, "Cyclic or missing member set")
        seen_sets.add(key)
        members = sets[key]["members"]
        require(sha(canonical(members)) == key, "Member set identity")
        paths = [m["path"] for m in members]
        require(len(paths) == len(set(paths)), "Duplicate archive member path")
        occurrences = total_bytes = nested = 0
        for m in members:
            path = Path(m["path"])
            require(not path.is_absolute() and ".." not in path.parts and "\\" not in m["path"], "Unsafe member path")
            if m["kind"] == "expanded_archive":
                o, b, n = expand(m["member_set"], stack + (key,))
                occurrences += o; total_bytes += b; nested += n + 1
            else:
                require(m["kind"] == "file" and m["sha256"] in objects, "Missing content reference")
                require(objects[m["sha256"]]["bytes"] == m["bytes"], "Content length mismatch")
                seen_objects.add(m["sha256"])
                occurrences += 1; total_bytes += m["bytes"]
        return occurrences, total_bytes, nested

    totals = [0, 0, 0]
    for a in artifacts.values():
        r = runs[a["run"]]
        require(a["head"] == r["head"] and a["run_attempt"] == r["attempt"] and a["workflow_path"] == r["path"], "Run identity mismatch")
        if a["recovery"] == "VERIFIED_EXPANDED":
            require("member_set_sha256" in a, "Recovered archive lacks member set")
            values = expand(a["member_set_sha256"])
            totals = [x + y for x, y in zip(totals, values)]
        else:
            require("member_set_sha256" not in a, "Unavailable archive has fabricated members")
    require(totals == [manifest["member_occurrences"], manifest["member_bytes"], manifest["expanded_nested_archives"]], "Recovered occurrence totals")
    require(seen_sets == set(sets) and seen_objects == set(objects), "Orphan references")
    # Annual continuation is physically separate; the frozen archive set above is unchanged.
    import runpy
    runpy.run_path(str(ROOT / "2026" / "verify.py"), run_name="__main__")
    verify_2027()
    print(f"PASS: {len(runs)} runs, {len(artifacts)} artifacts, {len(sets)} member sets, {len(objects)} payload identities, {len(bodies)} exact public report bodies")

if __name__ == "__main__":
    try:
        verify()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
