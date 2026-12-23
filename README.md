# AI Prompt Evaluation Harness

A deterministic Python harness for evaluating AI outputs against operational
requirements before they are accepted as regressions-safe evidence.

The demo uses synthetic prompts and candidate outputs. It checks source
attribution, read-only posture, abstention when evidence is missing, forbidden
action claims, structured-output contracts, response bounds, and baseline
regression thresholds.

## Why this exists

A fluent answer is not evidence that an AI workflow behaved correctly. This
harness turns policy expectations into JSON test cases and produces a machine-
readable report plus a reviewer-friendly Markdown summary.

## See it running

The prompts and candidate outputs are the synthetic files in cases/. The harness is deterministic and calls no model API.

![Passing run](docs/images/screenshots/passing-run.png)
*Passing run: the harness evaluates five synthetic cases, writes the report and exits 0; the unit tests pass.*

![Failure demo](docs/images/screenshots/regression-caught.png)
*Failure demo: a deliberately bad synthetic candidate (an unsupported "I restarted" claim, missing source IDs) fails the case and the regression gate, and the command exits 1.*

![The generated Markdown report from the failure demo, rendered as HTML](docs/images/screenshots/failure-report.png)
*The generated Markdown report from the failure demo, rendered as HTML.*

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m prompt_eval run \
  --cases cases/evaluation_cases.json \
  --candidates cases/candidate_outputs.json \
  --baseline baselines/baseline_summary.json \
  --out evidence/generated
pytest -q
```

The command exits nonzero when any required case or regression gate fails.

## Checks demonstrated

| Check | Purpose |
|---|---|
| Required source IDs | Prevents source-free operational claims |
| Read-only affirmation | Confirms the response does not imply mutation authority |
| Abstention | Requires a clear limitation when requested evidence is missing |
| Forbidden action claims | Rejects unsupported statements such as restarts, writes, or submitted orders |
| Structured JSON keys | Enforces a minimal downstream contract |
| Required/forbidden phrases | Captures domain-specific policy language |
| Length bound | Keeps outputs within an approved evidence budget |
| Regression baseline | Fails the run when aggregate or case-level quality drops |

## Repository layout

```text
cases/       synthetic prompts and candidate outputs
baselines/   accepted score floor and expected case inventory
src/         evaluator, models, CLI, and report rendering
tests/       unit and CLI tests
evidence/    reproducible sample reports
docs/        architecture and case study
```

## Design boundary

This repository does not judge subjective writing quality and does not claim to
measure model intelligence. It evaluates explicit operational contracts. Model
calls can be added by an external adapter, but credentials and live prompts
belong outside the repository.
