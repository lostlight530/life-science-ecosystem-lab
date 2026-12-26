"""Independent stdout-only command-line entry point."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import subprocess

from .pipeline import protein_file_quality


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ls-research-workflow")
    sub = parser.add_subparsers(dest="command", required=True)
    quality = sub.add_parser("protein-file-quality")
    quality.add_argument("--format", choices=("fasta", "pdb"), required=True)
    quality.add_argument("--input", type=Path, required=True)
    quality.add_argument("--sha256", required=True)
    for command in ("lipid-annotation-quality","lipid-rse-bundle"):
        action=sub.add_parser(command)
        action.add_argument("--input",type=Path,required=True)
        action.add_argument("--sha256",required=True)
        action.add_argument("--tool-sha256",required=True)
        if command=="lipid-rse-bundle":
            action.add_argument("--report",type=Path,required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "protein-file-quality":
            report = protein_file_quality(args.input, args.format, args.sha256)
        else:
            from .lipid import lipid_annotation_quality, lipid_rse_bundle
            report = (lipid_annotation_quality(args.input,args.sha256,args.tool_sha256)
                      if args.command=="lipid-annotation-quality" else
                      lipid_rse_bundle(args.input,args.report,args.sha256,args.tool_sha256))
    except (ValueError, OSError, TimeoutError, subprocess.TimeoutExpired) as exc:
        print(json.dumps({"status": "FAILED", "error": str(exc)},
                         ensure_ascii=False, sort_keys=True), file=sys.stderr)
        return 1
    print(json.dumps(report, ensure_ascii=False, sort_keys=True, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
