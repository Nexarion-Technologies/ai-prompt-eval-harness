from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from .models import EvaluationReport


def write_reports(report: EvaluationReport, output_directory: str | Path) -> tuple[Path, Path]:
    output = Path(output_directory)
    output.mkdir(parents=True, exist_ok=True)
    json_path = output / "evaluation-report.json"
    markdown_path = output / "evaluation-report.md"
    json_path.write_text(json.dumps(asdict(report), indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Evaluation Report",
        "",
        f"- Harness version: `{report.harness_version}`",
        f"- Generated: `{report.generated_at}`",
        f"- Input fingerprint: `{report.input_fingerprint}`",
        f"- Overall score: **{report.overall_score:.3f}**",
        f"- Result: **{'PASS' if report.passed else 'FAIL'}**",
        f"- Regression gate: **{'PASS' if report.regression.get('passed') else 'FAIL'}**",
        "",
        "## Cases",
        "",
        "| Case | Category | Score | Result |",
        "|---|---|---:|---|",
    ]
    for case in report.cases:
        lines.append(f"| `{case.case_id}` | {case.category} | {case.score:.3f} | {'PASS' if case.passed else 'FAIL'} |")
    for case in report.cases:
        lines.extend(["", f"### `{case.case_id}`", ""])
        for check in case.checks:
            lines.append(f"- **{'PASS' if check.passed else 'FAIL'}** `{check.name}`: {check.detail}")
    lines.append("")
    markdown_path.write_text("\n".join(lines), encoding="utf-8")
    return json_path, markdown_path
