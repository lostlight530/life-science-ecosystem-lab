"""Reconcile reviewed 2027 evidence with source-pinned prior-year identities."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
import hashlib
import json
import re

YEAR = Path(__file__).resolve().parent
ROOT = YEAR.parent
SHANGHAI = timezone(timedelta(hours=8))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

def records(paths):
    return [json.loads(line) for path in sorted(paths) for line in path.read_bytes().splitlines()]

def unique(rows, key):
    index = {row[key]: row for row in rows}
    require(len(index) == len(rows), "Duplicate " + key)
    return index

def stamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

def verify():
    m = json.loads((YEAR / "manifest.json").read_bytes())
    require(m["schema_version"] == "1.0" and m["year"] == 2027, "Annual identity")
    require(m["state"] == "PARTIAL_DAY_BASELINE", "Unreviewed 2027 state")
    require(m["previous_year_manifest_sha256"] == sha((ROOT / "2026/manifest.json").read_bytes()), "Prior annual identity")
    require(set(p.name for p in YEAR.iterdir()) == set(m["files"]) | {"README.md", "manifest.json", "verify.py"}, "Annual inventory")
    for name, info in m["files"].items():
        require(re.fullmatch(r"(?:runs|artifacts|member-sets|payload-identities|report-bodies)-[0-9]{2}\.jsonl|calendar\.json", name), "Unreviewed path")
        p = YEAR / name
        require(p.is_file() and not p.is_symlink(), "Expected annual file")
        raw = p.read_bytes()
        require(len(raw) == info["bytes"] and sha(raw) == info["sha256"], "Annual bytes")
        if name.endswith(".jsonl"):
            require(len([json.loads(x) for x in raw.splitlines()]) == info["rows"], "Annual rows")

    def prior(root_glob, year_glob):
        return records(ROOT.glob(root_glob)) + records((ROOT / "2026").glob(year_glob))
    def annual(prefix):
        return records(YEAR.glob(prefix + "-*.jsonl"))
    def bind(previous, current, key):
        old, new = unique(previous, key), unique(current, key)
        require(not set(old) & set(new), "Cross-year duplicate " + key)
        return old | new

    runs = unique(annual("runs"), "id")
    artifacts = unique(annual("artifacts"), "id")
    bind(prior("catalog/run-history-*.jsonl", "runs-*.jsonl"), list(runs.values()), "id")
    old_artifacts = [row for cat in ("asset-verification", "ci-diagnostics", "daily-continuity", "portable-packages")
                     for row in records(ROOT.glob("catalog/" + cat + "-*.jsonl"))]
    old_artifacts += records((ROOT / "2026").glob("artifacts-*.jsonl"))
    bind(old_artifacts, list(artifacts.values()), "id")
    require(not set(artifacts) & {x["artifact_id"] for x in records(ROOT.glob("catalog/historical-not-visible-*.jsonl"))}, "Earlier reference-only Artifact identity")
    require(all(stamp(x["created"]).astimezone(SHANGHAI).year == 2027 for x in [*runs.values(), *artifacts.values()]), "Creation-year boundary")
    require(len(runs) == m["visible_run_count"] and dict(Counter(x["conclusion"] for x in runs.values())) == m["run_conclusions"], "Run census")
    require(len(artifacts) == m["artifact_count"] and dict(Counter(x["recovery"] for x in artifacts.values())) == m["recovery_states"], "Artifact census")
    require(max(x["created"] for x in runs.values()) == m["latest_run_created_utc"], "Latest Run")
    sets = bind(prior("catalog/member-sets-*.jsonl", "member-sets-*.jsonl"), annual("member-sets"), "set_sha256")
    objects = bind(prior("catalog/payload-identities-*.jsonl", "payload-identities-*.jsonl"), annual("payload-identities"), "sha256")
    visited_sets, visited_objects = set(), set()

    def expand(key, stack=()):
        require(key in sets and key not in stack, "Member graph")
        members = sets[key]["members"]
        require(sha(canonical(members)) == key, "Member identity")
        require(len({x["path"] for x in members}) == len(members), "Duplicate path")
        visited_sets.add(key)
        counts = [0, 0, 0]
        for member in members:
            path = Path(member["path"])
            require(not path.is_absolute() and ".." not in path.parts and "\\" not in member["path"], "Unsafe path")
            if member["kind"] == "expanded_archive":
                counts = [x + y for x, y in zip(counts, expand(member["member_set"], stack + (key,)))]
                counts[2] += 1
            else:
                require(member["kind"] == "file" and member["sha256"] in objects, "Missing payload")
                require(objects[member["sha256"]]["bytes"] == member["bytes"], "Payload bytes")
                visited_objects.add(member["sha256"])
                counts[0] += 1
                counts[1] += member["bytes"]
        return counts

    totals = [0, 0, 0]
    for a in artifacts.values():
        run = runs[a["run"]]
        require((a["head"], a["run_attempt"], a["workflow_path"], a["run_created_at_utc"]) ==
                (run["head"], run["attempt"], run["path"], run["created"]), "Run binding")
        require(stamp(a["created"]) >= stamp(run["created"]), "Artifact chronology")
        if a["recovery"] == "VERIFIED_EXPANDED":
            totals = [x + y for x, y in zip(totals, expand(a["member_set_sha256"]))]
        else:
            require("member_set_sha256" not in a, "Unverified member set")
    require(totals == [m["member_occurrences"], m["member_bytes"], m["nested_archives"]], "Member totals")
    require({v["set_sha256"] for v in annual("member-sets")} <= visited_sets, "Orphan member sets")
    require({v["sha256"] for v in annual("payload-identities")} <= visited_objects, "Orphan payload")
    new_payloads = unique(annual("payload-identities"), "sha256")
    require(len(annual("member-sets")) == m["distinct_member_sets"], "Distinct member sets")
    require(len(new_payloads) == m["unique_payloads"] and sum(v["bytes"] for v in new_payloads.values()) == m["unique_payload_bytes"], "Distinct payload totals")
    bodies = unique(annual("report-bodies"), "sha256")
    require(set(bodies) == {k for k, v in new_payloads.items() if v["public_body"] == "EXACT_UTF8"}, "Report closure")
    for key, report in bodies.items():
        raw = report["text"].encode("utf-8")
        require(sha(raw) == key and len(raw) == report["bytes"] == new_payloads[key]["bytes"], "Report bytes")
        require(json.loads(raw)["kind"] in {"INSTITUTIONAL_PUBLIC_DEFAULTS_SELF_CHECK", "PROJECT_CUSTOM_DAILY_EXECUTION", "PROJECT_CUSTOM_SELF_CHECK"}, "Unreviewed report family")
    require(len(bodies) == m["public_exact_report_bodies"] and sum(x["bytes"] for x in bodies.values()) == m["public_exact_report_bytes"], "Report totals")
    calendar = json.loads((YEAR / "calendar.json").read_bytes())
    def empty():
        return {"runs": 0, "conclusions": {}, "scheduled": 0, "artifacts": 0, "recovered_artifacts": 0}
    for label, tz in (("Asia/Shanghai", SHANGHAI), ("UTC", timezone.utc)):
        days = {k: empty() for k in calendar[label]["days"]}
        for r in runs.values():
            d = days[stamp(r["created"]).astimezone(tz).date().isoformat()]
            d["runs"] += 1
            d["conclusions"][r["conclusion"]] = d["conclusions"].get(r["conclusion"], 0) + 1
            d["scheduled"] += int(r["event"] == "schedule")
        for a in artifacts.values():
            d = days[stamp(a["created"]).astimezone(tz).date().isoformat()]
            d["artifacts"] += 1
            d["recovered_artifacts"] += int(a["recovery"] == "VERIFIED_EXPANDED")
        require(days == calendar[label]["days"], "Daily calendar " + label)
        months = {}
        for day, d in days.items():
            month = months.setdefault(day[:7], empty())
            for k in ("runs", "scheduled", "artifacts", "recovered_artifacts"):
                month[k] += d[k]
            for k, n in d["conclusions"].items():
                month["conclusions"][k] = month["conclusions"].get(k, 0) + n
        require(months == calendar[label]["months"], "Monthly calendar " + label)
    observed = m["schedule_visibility_recheck"]
    require(observed["returned_count"] == len(observed["visible_schedule_run_ids"]), "Schedule visibility count")
    if observed["status"] == "NOT_OBSERVED_AT_CUTOFF":
        require(not observed["visible_schedule_run_ids"], "Invalid schedule observation")
    print(f"PASS: 2027 continuation {len(runs)} Run identities, {len(artifacts)} Artifact identities; prior-year closure verified")

if __name__ == "__main__":
    verify()
