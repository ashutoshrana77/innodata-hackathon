# Innodata AI Hackathon – slide content (copy into the template)

**Slide 1** – Team Name: [your team] · Team Leader: [name] · Problem Statement: *Coding Task Factory – automated generation of verifiable coding & multimodal evaluation tasks*

**Slide 2 – Brief about the Idea**
An automated pipeline that generates feature requirements, reference implementations, pytest suites, synthetic images and verifiable reference answers, validates them, runs target AI models on them and reports accuracy, regressions and failure modes.

**Slide 3 – Differentiation / How it solves / USP**
- Static benchmarks (HumanEval, SWE-bench style) are hand-built, leak into training data and saturate. We *procedurally generate* tasks from a seed → new benchmark every release.
- Ground truth by construction: reference code + generated tests; images rendered from parameters and re-verified from pixels. No LLM-as-judge, no subjective grading.
- Validation gate rejects broken tasks (reference must pass; tests must fail on a stub; pixel-derived answer must match).
- Regression-safe: same seed ⇒ identical tasks; model versions compared on identical tasks (pass→fail flagged).
- USP: objective, scalable, leakage-resistant, zero-API-cost to run the pipeline itself.

**Slide 4 – Features**
Task generator (6 coding families + 2 multimodal families × 3 difficulties) · Validation gate · Sandboxed test runner · Model adapters (Claude API + simulated) · Regression diff · Failure taxonomy · Markdown + HTML dashboard · CLI · canary-based contamination check.

**Slide 5 – Process flow** (use the mermaid diagram in README.md)
Spec → Generator → Task package → Validation gate (reject/accept) → Evaluator ← Target models → Report.

**Slide 6 – Wireframe**: CLI `python cli.py run` + `out/dashboard.html` (accuracy bars per model/type/difficulty, regression summary, failure table, task thumbnails).

**Slide 7 – Architecture**: families.py / vision.py → package.py → validate.py + sandbox.py → evaluate.py + models.py → report.py.

**Slide 8 – Tech**: Python, pytest, Pillow, Anthropic API (Claude, multimodal), subprocess sandbox (Docker/Harbor-ready).

**Slide 9 – Cost**: near-zero; generation and validation are fully local. Model cost only for the target-model evaluation step (event credits).

**Slide 10 – Deliverables**: runnable source, 36 sample task packages, validation log, README, live demo (`python cli.py run`, ~40 s).
