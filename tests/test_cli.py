from pathlib import Path

from prompt_eval.cli import main


def test_cli_writes_reports(tmp_path: Path):
    result = main([
        "run",
        "--cases", "cases/evaluation_cases.json",
        "--candidates", "cases/candidate_outputs.json",
        "--baseline", "baselines/baseline_summary.json",
        "--out", str(tmp_path),
    ])
    assert result == 0
    assert (tmp_path / "evaluation-report.json").exists()
    assert (tmp_path / "evaluation-report.md").exists()
