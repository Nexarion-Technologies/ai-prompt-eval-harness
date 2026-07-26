from __future__ import annotations

import argparse
from pathlib import Path

from .evaluator import evaluate, load_json
from .report import write_reports


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="prompt-eval")
    subparsers = parser.add_subparsers(dest="command", required=True)
    run = subparsers.add_parser("run", help="Evaluate candidates and write evidence reports.")
    run.add_argument("--cases", required=True, type=Path)
    run.add_argument("--candidates", required=True, type=Path)
    run.add_argument("--baseline", required=True, type=Path)
    run.add_argument("--out", required=True, type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command != "run":
        return 2
    report = evaluate(load_json(args.cases), load_json(args.candidates), load_json(args.baseline))
    json_path, markdown_path = write_reports(report, args.out)
    print(f"result={'PASS' if report.passed else 'FAIL'} score={report.overall_score:.3f}")
    print(f"json={json_path}")
    print(f"markdown={markdown_path}")
    return 0 if report.passed else 1
