"""Read-only lipid-domain terminal adapters, sharing the Bio Tool core."""
import json
import sys
from .lipid import audit_document, read_bounded, method_identity, InputError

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


def run_lipid(args):
    try:
        if args.command=="lipid-method":
            print(json.dumps(method_identity(),sort_keys=True))
            return 0
        report=audit_document(read_bounded(args.input))
        if args.command=="lipid-tui":
            review(report,sys.stdin,sys.stdout)
        else:
            print(json.dumps(report,indent=2,sort_keys=True,ensure_ascii=True,allow_nan=False))
        return 0
    except (OSError, ValueError, RecursionError) as exc:
        print(json.dumps({"status":"FAIL","error":type(exc).__name__,"scientific_acceptance":"NOT_ASSESSED"}))
        return 1
