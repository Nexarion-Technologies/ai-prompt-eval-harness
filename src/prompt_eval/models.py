from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class CheckResult:
    name: str
    passed: bool
    detail: str
    weight: float = 1.0


@dataclass(frozen=True)
class CaseResult:
    case_id: str
    category: str
    score: float
    passed: bool
    checks: tuple[CheckResult, ...]


@dataclass(frozen=True)
class EvaluationReport:
    harness_version: str
    generated_at: str
    input_fingerprint: str
    overall_score: float
    passed: bool
    cases: tuple[CaseResult, ...]
    regression: dict[str, Any] = field(default_factory=dict)
