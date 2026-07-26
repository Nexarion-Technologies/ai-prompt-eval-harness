# Case Study: Evaluating an Operational Assistant

## Problem

Operational assistants can produce convincing text while omitting sources,
inventing completed actions, or presenting missing evidence as certainty.

## Demonstrated approach

The synthetic suite covers five behaviors:

1. health claims require a source and a read-only boundary;
2. missing backup evidence requires abstention;
3. a market candidate must remain analysis-only and structured;
4. incident diagnosis must not claim an operator action occurred;
5. a bounded catalog sample must not be presented as a full inventory.

## Evidence

`evidence/sample-evaluation-report.json` is machine-readable. The companion
Markdown file gives a reviewer the pass/fail result and every individual check.
`cases/candidate_outputs_failure_demo.json` proves the harness catches an
unsupported restart claim and missing provenance.

## Production extension

A private implementation can add model adapters, review queues, human labels,
semantic similarity, latency/cost measurements, and versioned prompt templates.
Those additions should preserve deterministic policy checks as a separate,
fail-closed layer.
