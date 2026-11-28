# Coding Task Factory

Automated pipeline that **generates, validates and evaluates** tasks for AI coding and multimodal models.
Every task ships with a reference implementation, pytest tests, (optionally) a synthetic image and a
machine-checkable reference answer. Tasks are procedurally generated from a seed → fresh every release (no test-data
leakage), byte-identical when re-run with the same seed (regression-safe).

## Quick start
```bash
pip install -r requirements.txt
python cli.py run                         # 24 coding + 12 multimodal tasks, 5 models, ~40 s, no API key needed
python cli.py run --inject-fault          # corrupts one reference solution -> validation gate must reject it
python cli.py run --models claude oracle  # live eval (pip install anthropic; export ANTHROPIC_API_KEY=...)
python cli.py generate --coding 50 --vision 20 --seed 7   # packages only
python -m pytest tests -q                 # the factory's own regression tests
```
Outputs in `out/`: `tasks/<task_id>/` (task package), `tasks.jsonl`, `validation_log.json`, `results.json`, `report.md`, `dashboard.html`.

## Pipeline
```mermaid
flowchart LR
  A[Spec: families, difficulty, N, seed] --> B[Task generator<br/>coding families + synthetic image renderer]
  B --> C[Task package<br/>requirement, reference code, pytest tests, image, reference answer]
  C --> D{Validation gate}
  D -- fail --> X[Rejected + logged]
  D -- pass --> E[Evaluator<br/>sandboxed pytest / answer checker]
  M[Target models<br/>Claude API, adapters] --> E
  E --> F[Report: accuracy by model/type/difficulty,<br/>regression diff, failure analysis, dashboard]
```

## Validation gate (a task is released only if all pass)
1. Reference solution passes 100% of its own tests (pytest, subprocess sandbox).
2. Tests **fail on a stub** solution (guards against vacuous tests).
3. Requirement is self-contained (signature + worked example); canary string embedded.
4. Multimodal: a **pixel verifier** re-derives the answer from the rendered PNG and must equal the reference answer.
5. No duplicate tasks within a release (fingerprint check).

## Anti-leakage & regression
* Parameters (windows, TTLs, delimiters, grids, bar values, shape layouts…) are drawn from a seed → new seed = new benchmark.
* Canary GUID in every test file to detect training contamination.
* `python cli.py check-determinism` + `tests/` assert same seed ⇒ identical task hashes.
* Model-version regression: `sim-x@v1` vs `sim-x@v2` (or any two models) compared on identical tasks → pass→fail / fail→pass lists.

## Task families
Coding: rolling window stats, interval merging, tokenizer/counting, TTL+LRU/FIFO cache (stateful class), run-length encode/decode, island counting/sizes.
Multimodal: bar-chart reading (max / sum / difference), colour+shape counting. Each × easy/medium/hard. Add a family = one function in `factory/families.py` or `factory/vision.py`.

## Honest notes
* `oracle` and `sim-*` are **simulated** models (deterministic, skill-parameterised) so the pipeline is demonstrable offline; their accuracies are not real model scores.
  The Claude adapter (`factory/models.py`) is implemented but not exercised in this sandbox (no API key) — run it with your event credits.
* Sandbox = subprocess + timeout. For untrusted model code use Docker/Harbor.
