"""Read-only terminal interfaces. All machine results go to stdout."""
import argparse
import json
import sys
from pathlib import Path
from .contract import audit_document, InputError
from .workflow import read_bounded, run_workflow, rse_bundle


def emit(value):
    print(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=True, allow_nan=False))


def review(report, stdin, stdout):
    """Line-oriented TUI, same core audit data, no persistence or acceptance."""
    def line(value):
        print(value, file=stdout, flush=True)
    rows = report["results"]
    line("LS Lipid | read-only review | scientific acceptance: " + report["scientific_acceptance"])
    line(json.dumps(report["counts"], sort_keys=True))
    for i, row in enumerate(rows, 1):
        line(f"{i}. {json.dumps(row['id'], ensure_ascii=True)} {row['status']} {json.dumps(row['annotation'], ensure_ascii=True)}")
    while True:
        line("Enter row number to inspect, q to quit:")
        choice = stdin.readline(32)
        if not choice or choice.strip().lower() == "q":
            return
        if not choice.endswith("\n") and len(choice) == 32:
            # Avoid processing a truncated unbounded line.
            while choice and not choice.endswith("\n"):
                choice = stdin.readline(32)
            continue
        try:
            index = int(choice.strip())
        except ValueError:
            line("Invalid choice")
            continue
        if 1 <= index <= len(rows):
            line(json.dumps(rows[index - 1], indent=2, sort_keys=True, ensure_ascii=True))
        else:
            line("Unknown row")


def tool_main(argv=None):
    p = argparse.ArgumentParser(description="Bounded lipid annotation audit")
    p.add_argument("command", choices=["audit", "tui"])
    p.add_argument("--input", required=True, type=Path)
    a = p.parse_args(argv)
    try:
        report = audit_document(read_bounded(a.input))
        if a.command == "tui":
            review(report, sys.stdin, sys.stdout)
        else:
            emit(report)
        return 0
    except (OSError, InputError, ValueError, RecursionError) as exc:
        emit({"status": "FAIL", "error": type(exc).__name__, "scientific_acceptance": "NOT_ASSESSED"})
        return 1


def contract_main(argv=None):
    p = argparse.ArgumentParser(description="Lipid domain contract assessment")
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--require-consistent", action="store_true")
    a = p.parse_args(argv)
    try:
        report = audit_document(read_bounded(a.input))
        c = report["counts"]
        status = "FAIL" if c["INCONSISTENT"] else ("INDETERMINATE" if c["UNRESOLVED"] or c["UNSUPPORTED"] else "PASS")
        emit({"kind": "LS_LIPID_DOMAIN_CONTRACT", "schema_version": "0.1.0", "status": status, "audit": report})
        return 1 if status == "FAIL" else (2 if a.require_consistent and status != "PASS" else 0)
    except (OSError, InputError, ValueError, RecursionError) as exc:
        emit({"status": "FAIL", "error": type(exc).__name__})
        return 1


def workflow_main(argv=None):
    p = argparse.ArgumentParser(description="Pinned offline lipid workflow")
    p.add_argument("command", choices=["run", "rse-bundle"])
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--sha256", required=True)
    p.add_argument("--report", type=Path)
    a = p.parse_args(argv)
    try:
        if a.command == "run" and a.report is None:
            emit(run_workflow(a.input, a.sha256))
        elif a.command == "rse-bundle" and a.report is not None:
            emit(rse_bundle(a.input, a.report, a.sha256))
        else:
            raise InputError("report only required for rse-bundle")
        return 0
    except (OSError, InputError, ValueError, RecursionError) as exc:
        emit({"execution_status": "FAILED", "error": type(exc).__name__, "scientific_acceptance": "NOT_ASSESSED"})
        return 1
