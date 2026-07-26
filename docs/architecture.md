# Architecture

```mermaid
flowchart LR
    C[JSON cases] --> E[Deterministic evaluator]
    O[Candidate outputs] --> E
    B[Baseline thresholds] --> E
    E --> J[JSON evidence]
    E --> M[Markdown report]
    E --> X[Pass/fail exit code]
```

The evaluator does not call a model. An external workflow can write candidate
outputs in the documented format, then invoke this harness as a release or
acceptance gate. Every result includes an input fingerprint so the report can be
traced to the exact synthetic case, candidate, and baseline documents.

Checks are intentionally explicit and inspectable. This is better suited to
operational contracts than an opaque aggregate score that cannot explain which
boundary failed.
