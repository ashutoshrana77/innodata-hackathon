# INNODATA HACKATHON — Coding Task Factory

A reproducible task-generation and evaluation pipeline for coding and multimodal AI systems, presented with an interactive, report-driven dashboard. The same seed produces byte-identical task packages; reference implementations, generated tests, pixel-derived answers, and validation checks provide objective ground truth.

## Explore the showcase

The website is a static, responsive page at the repository root. It visualizes the supplied run data in `factory/out/results.json` and presents the architecture, pipeline, validation outcome, regression summary, task families, and local run instructions. The `app.js` filters model accuracy, difficulty mix, family accuracy, and failure modes from the provided JSON.

The repository includes a GitHub Actions workflow that deploys the root site to GitHub Pages on pushes to `main`. Once Pages is enabled for the repository with **GitHub Actions** as the source, the website is served at `https://ashutoshrana77.github.io/innodata-hackathon/`.

## Run the task factory

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r factory/requirements.txt
cd factory
python cli.py run
```

The default offline run generates 24 coding and 12 multimodal tasks and exercises simulated model adapters. Other useful commands:

```bash
python cli.py run --inject-fault
python cli.py run --models claude oracle
python cli.py generate --coding 50 --vision 20 --seed 7
python -m pytest tests -q
```

Live Claude evaluation is optional and needs the `anthropic` package and an `ANTHROPIC_API_KEY`; do not commit API keys. For untrusted model-generated code, use Docker/Harbor rather than the demo subprocess sandbox.

## Supplied evaluation snapshot

Run `20261128-174533` used seed `2026` and took 41.6 seconds. The factory produced 36 tasks: 35 validated and one rejected because its reference solution failed its own tests. Same-seed regeneration passed its byte-identical hash check. The report's `oracle` and `sim-*` models are **simulated**, not live model measurements. In the version comparison, simulated `sim-mid` moved from 57% to 69%, with four improvements and zero pass-to-fail regressions. The details and limitations are preserved in `SAMPLE_EVALUATION_REPORT.md` and the original outputs under `factory/out/`.

## Project map

- `index.html`, `styles.css`, `app.js` — showcase and interactive analytics.
- `factory/cli.py`, `factory/factory/` — Python task generation, validation, model adapters, sandboxing, and reporting.
- `factory/tests/` — factory tests.
- `factory/out/` — generated task packages, sample report, dashboard, validation log, and results snapshot.
- `SUBMISSION_CONTENT.md` — supplied hackathon slide content.

## Data and provenance

Dashboard values are read from the supplied JSON rather than fabricated. The 35 validated tasks and one rejected task are reported distinctly. The site's family summary and overall validation count reflect the accompanying run report. Model rows are clearly marked as simulated.
