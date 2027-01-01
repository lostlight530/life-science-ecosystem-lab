"""Reconcile the bounded annual continuation with the frozen archive."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone, timedelta
import hashlib
import json

YEAR = Path(__file__).resolve().parent
ROOT = YEAR.parent

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def unique(rows, key):
    index = {row[key]: row for row in rows}
    require(len(index) == len(rows), "Duplicate " + key)
    return index

def verify():
    manifest = json.loads((YEAR / "manifest.json").read_text(encoding="utf-8"))
    baseline = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    require(manifest["frozen_baseline_manifest_sha256"] == sha((ROOT / "manifest.json").read_bytes()), "Frozen baseline changed")
    require(manifest["state"] in {"PARTIAL_YEAR_END_CHECKPOINT", "YEAR_END_VISIBLE_CENSUS"}, "Unreviewed closure state")
    if manifest["state"] == "YEAR_END_VISIBLE_CENSUS":
        cutoff = datetime.fromisoformat(manifest["year_boundary_utc"].replace("Z", "+00:00"))
        retrieved = datetime.fromisoformat(manifest["artifact_metadata_and_recovery_cutoff_utc"].replace("Z", "+00:00"))
        require(cutoff == datetime(2026, 12, 31, 16, tzinfo=timezone.utc) and retrieved >= cutoff, "Year-end boundary")
        require(manifest["subsequent_capture"][-1]["inclusive_query_end_utc"] == "2026-12-31T15:59:59Z", "Year-end query cutoff")
    files = {}
    for name, expected in manifest["files"].items():
        path = YEAR / name
        require(path.parent == YEAR, "Invalid continuation path")
        raw = path.read_bytes()
        require(len(raw) == expected["bytes"] and sha(raw) == expected["sha256"], "Continuation byte identity")
        if name.endswith(".jsonl"):
            files[name] = [json.loads(line) for line in raw.splitlines()]
            require(len(files[name]) == expected["rows"], "Continuation row count")
    require({p.name for p in YEAR.iterdir()} == set(manifest["files"]) | {"README.md", "manifest.json", "verify.py"}, "Unexpected annual file")
    def old(pattern):
        return [json.loads(line) for p in sorted(ROOT.glob(pattern)) for line in p.read_bytes().splitlines()]
    def new(prefix):
        return [row for name, rows in files.items() if name.startswith(prefix + "-") for row in rows]
    def combine(a, b, key):
        x, y = unique(a, key), unique(b, key)
        require(not set(x) & set(y), "Baseline/continuation duplicate " + key)
        return x | y
    runs = combine(old("catalog/run-history-*.jsonl"), new("runs"), "id")
    historical = [row for category in ("asset-verification", "ci-diagnostics", "daily-continuity", "portable-packages") for row in old("catalog/" + category + "-*.jsonl")]
    artifacts = combine(historical, new("artifacts"), "id")
    require(not set(artifacts) & {row["artifact_id"] for row in old("catalog/historical-not-visible-*.jsonl")}, "Previously referenced unavailable artifact ID")
    shanghai = timezone(timedelta(hours=8))
    require(all(datetime.fromisoformat(x["created"].replace("Z", "+00:00")).astimezone(shanghai).year == 2026
                for x in [*runs.values(), *artifacts.values()]), "2026 creation-year boundary")
    sets = combine(old("catalog/member-sets-*.jsonl"), new("member-sets"), "set_sha256")
    payloads = combine(old("catalog/payload-identities-*.jsonl"), new("payload-identities"), "sha256")
    require(len(runs) == manifest["cumulative_visible_run_identities"] == baseline["visible_run_count"] + len(new("runs")), "Run census")
    require(dict(Counter(r["conclusion"] for r in runs.values())) == manifest["cumulative_run_conclusions"], "Run verdicts")
    require(len(artifacts) == manifest["cumulative_artifact_identities"] == baseline["initial_visible_artifact_count"] + len(new("artifacts")), "Artifact census")
    require(dict(Counter(a["recovery"] for a in new("artifacts"))) == manifest["additional_recovery_states"], "Recovery status")
    visited_sets, visited_payloads = set(), set()
    def expand(key, stack=()):
        require(key in sets and key not in stack, "Invalid member graph")
        members = sets[key]["members"]
        require(sha(canonical(members)) == key, "Member-set digest")
        visited_sets.add(key)
        result = [0, 0, 0]
        require(len({m["path"] for m in members}) == len(members), "Duplicate member path")
        for m in members:
            path = Path(m["path"])
            require(not path.is_absolute() and ".." not in path.parts and "\\" not in m["path"], "Unsafe path")
            if m["kind"] == "expanded_archive":
                counts = expand(m["member_set"], stack + (key,))
                result = [x + y for x, y in zip(result, counts)]
                result[2] += 1
            else:
                require(m["kind"] == "file" and m["sha256"] in payloads, "Missing payload")
                require(payloads[m["sha256"]]["bytes"] == m["bytes"], "Payload size")
                visited_payloads.add(m["sha256"])
                result[0] += 1
                result[1] += m["bytes"]
        return result
    totals = [0, 0, 0]
    for artifact in new("artifacts"):
        run = runs[artifact["run"]]
        require((artifact["head"], artifact["run_attempt"], artifact["workflow_path"]) == (run["head"], run["attempt"], run["path"]), "Run binding")
        if artifact["recovery"] == "VERIFIED_EXPANDED":
            totals = [x + y for x, y in zip(totals, expand(artifact["member_set_sha256"]))]
        else:
            require("member_set_sha256" not in artifact, "Unverified member set")
    require(totals == [manifest["additional_member_occurrences"], manifest["additional_member_bytes"], manifest["additional_nested_archives"]], "Occurrence totals")
    require({x["set_sha256"] for x in new("member-sets")} <= visited_sets, "Orphan new member set")
    require({x["sha256"] for x in new("payload-identities")} <= visited_payloads, "Orphan new payload")
    bodies = unique(new("report-bodies"), "sha256")
    exact = {p["sha256"] for p in new("payload-identities") if p["public_body"] == "EXACT_UTF8"}
    require(set(bodies) == exact, "Annual body closure")
    for key, body in bodies.items():
        raw = body["text"].encode("utf-8")
        require(sha(raw) == key and len(raw) == body["bytes"] == payloads[key]["bytes"], "Exact report identity")
        require(json.loads(body["text"])["kind"] in {"INSTITUTIONAL_PUBLIC_DEFAULTS_SELF_CHECK", "PROJECT_CUSTOM_DAILY_EXECUTION", "PROJECT_CUSTOM_SELF_CHECK"}, "Unreviewed report kind")
    require(len(bodies) == manifest["additional_public_exact_report_bodies"], "Exact body count")
    require(sum(b["bytes"] for b in bodies.values()) == manifest["additional_public_exact_report_bytes"], "Exact body byte count")
    require(len(new("member-sets")) == manifest["additional_distinct_member_sets"], "Member set count")
    require(len(new("payload-identities")) == manifest["additional_unique_payloads"], "Unique payload count")
    require(sum(p["bytes"] for p in new("payload-identities")) == manifest["additional_unique_payload_bytes"], "Unique payload bytes")
    calendar = json.loads((YEAR / "calendar.json").read_text())
    for label, tz in (("UTC", timezone.utc), ("Asia/Shanghai", timezone(timedelta(hours=8)))):
        def day(ts):
            return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(tz).date().isoformat()
        days = calendar[label]["days"]
        expected = {k: {"runs":0, "conclusions":{}, "scheduled":0, "artifacts":0, "recovered_artifacts":0} for k in days}
        for r in runs.values():
            d = expected[day(r["created"])]
            d["runs"] += 1
            d["conclusions"][r["conclusion"]] = d["conclusions"].get(r["conclusion"], 0) + 1
            d["scheduled"] += int(r["event"] == "schedule")
        for a in artifacts.values():
            d = expected[day(a["created"])]
            d["artifacts"] += 1
            d["recovered_artifacts"] += int(a["recovery"] == "VERIFIED_EXPANDED")
        require(days == expected, "Daily reconciliation " + label)
        months = {}
        for date, d in days.items():
            m = months.setdefault(date[:7], {"runs":0, "conclusions":{}, "scheduled":0, "artifacts":0, "recovered_artifacts":0})
            for k in ("runs","scheduled","artifacts","recovered_artifacts"):
                m[k] += d[k]
            for k,n in d["conclusions"].items():
                m["conclusions"][k] = m["conclusions"].get(k, 0) + n
        require(months == calendar[label]["months"], "Monthly reconciliation " + label)
    print(f"PASS: annual continuation {len(new('runs'))} additional runs, {len(new('artifacts'))} additional artifacts; {len(runs)} cumulative run identities, {len(artifacts)} cumulative artifact identities")

if __name__ == "__main__":
    verify()
