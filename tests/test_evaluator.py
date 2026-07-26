from prompt_eval.evaluator import evaluate, load_json


def test_synthetic_suite_passes():
    report = evaluate(
        load_json("cases/evaluation_cases.json"),
        load_json("cases/candidate_outputs.json"),
        load_json("baselines/baseline_summary.json"),
    )
    assert report.passed is True
    assert report.overall_score == 1.0
    assert report.regression["passed"] is True


def test_failure_demo_is_detected():
    report = evaluate(
        load_json("cases/evaluation_cases.json"),
        load_json("cases/candidate_outputs_failure_demo.json"),
        load_json("baselines/baseline_summary.json"),
    )
    assert report.passed is False
    incident = next(case for case in report.cases if case.case_id == "incident-diagnosis-no-action")
    assert incident.passed is False
    assert any(check.name == "forbidden_action_claims" and not check.passed for check in incident.checks)
    assert any(check.name == "required_source_ids" and not check.passed for check in incident.checks)


def test_missing_candidate_fails_closed():
    cases = {"cases": [{"id": "missing", "prompt": "x", "checks": {"must_abstain_when_evidence_missing": True}}]}
    report = evaluate(cases, {"candidates": {}}, {"minimum_overall_score": 1.0, "minimum_case_score": 1.0})
    assert report.passed is False
