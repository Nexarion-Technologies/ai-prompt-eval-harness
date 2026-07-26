#!/usr/bin/env bash
set -euo pipefail
python -m prompt_eval run \
  --cases cases/evaluation_cases.json \
  --candidates cases/candidate_outputs.json \
  --baseline baselines/baseline_summary.json \
  --out evidence/generated
