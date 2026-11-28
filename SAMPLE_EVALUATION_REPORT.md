# Evaluation Report

*Run `20261128-174533` · seed 2026 · 36 tasks generated, 35 validated, 1 rejected*

## 1. Task generation & validation

| Task | Type | Family | Difficulty | Tests | Status |
|---|---|---|---|---|---|
| `CTF-INTE-0c27a8f5` | coding | intervals | hard | 9 | REJECTED: reference solution fails its own tests |
| `CTF-ROLL-9f9575b7` | coding | rolling | hard | 9 | VALIDATED |
| `CTF-ROLL-60f4d8b2` | coding | rolling | easy | 9 | VALIDATED |
| `CTF-ROLL-af6aaaab` | coding | rolling | medium | 9 | VALIDATED |
| `CTF-RLE-73dfcad0` | coding | rle | medium | 9 | VALIDATED |
| `CTF-INTE-b3ee1cee` | coding | intervals | medium | 9 | VALIDATED |
| `CTF-CACH-ca7cdf02` | coding | cache | hard | 5 | VALIDATED |
| `CTF-TOKE-92b851b2` | coding | tokens | medium | 9 | VALIDATED |
| `CTF-ISLA-fb8e1b0b` | coding | islands | medium | 10 | VALIDATED |
| `CTF-TOKE-d4a3ba69` | coding | tokens | easy | 9 | VALIDATED |
| `CTF-TOKE-c1a5b7bd` | coding | tokens | hard | 9 | VALIDATED |
| `CTF-RLE-e403b12f` | coding | rle | easy | 9 | VALIDATED |
| `CTF-CACH-70aec251` | coding | cache | easy | 5 | VALIDATED |
| `CTF-ISLA-4ea4aa34` | coding | islands | easy | 10 | VALIDATED |
| `CTF-RLE-477f6761` | coding | rle | hard | 18 | VALIDATED |
| `CTF-ISLA-7f2f1219` | coding | islands | hard | 10 | VALIDATED |
| `CTF-CACH-569f2e4a` | coding | cache | medium | 5 | VALIDATED |
| `CTF-INTE-3c76110f` | coding | intervals | easy | 9 | VALIDATED |
| `CTF-INTE-24128b0b` | coding | intervals | hard | 9 | VALIDATED |
| `CTF-ROLL-3be5280c` | coding | rolling | hard | 9 | VALIDATED |
| `CTF-ROLL-33f7433a` | coding | rolling | easy | 9 | VALIDATED |
| `CTF-ROLL-77839c61` | coding | rolling | medium | 9 | VALIDATED |
| `CTF-RLE-fe5a6b9c` | coding | rle | medium | 9 | VALIDATED |
| `CTF-INTE-3b3243b5` | coding | intervals | medium | 9 | VALIDATED |
| `CTF-SHAP-3c52a5a2` | multimodal | shape_count | hard | 1 | VALIDATED |
| `CTF-BAR_-6b22f03b` | multimodal | bar_chart | hard | 1 | VALIDATED |
| `CTF-SHAP-df77d0fd` | multimodal | shape_count | easy | 1 | VALIDATED |
| `CTF-BAR_-4b921ebe` | multimodal | bar_chart | medium | 1 | VALIDATED |
| `CTF-BAR_-3be3d876` | multimodal | bar_chart | easy | 1 | VALIDATED |
| `CTF-SHAP-5c9a1f07` | multimodal | shape_count | medium | 1 | VALIDATED |
| `CTF-SHAP-04968f3b` | multimodal | shape_count | hard | 1 | VALIDATED |
| `CTF-BAR_-2bd0794f` | multimodal | bar_chart | hard | 1 | VALIDATED |
| `CTF-SHAP-5514761c` | multimodal | shape_count | easy | 1 | VALIDATED |
| `CTF-BAR_-216dd051` | multimodal | bar_chart | medium | 1 | VALIDATED |
| `CTF-BAR_-2bd8b483` | multimodal | bar_chart | easy | 1 | VALIDATED |
| `CTF-SHAP-8dc6a56d` | multimodal | shape_count | medium | 1 | VALIDATED |

Factory determinism check (same seed regenerates byte-identical tasks): **PASS (identical hashes on regeneration)**

## 2. Accuracy

| Model | Overall |
|---|---|
| oracle *(simulated)* | **100%** (35/35) |
| sim-weak *(simulated)* | **9%** (3/35) |
| sim-mid@v1 *(simulated)* | **57%** (20/35) |
| sim-mid@v2 *(simulated)* | **69%** (24/35) |
| sim-strong *(simulated)* | **77%** (27/35) |

### By task type

| Model | coding | multimodal |
|---|---|---|
| oracle *(simulated)* | 100% (23/23) | 100% (12/12) |
| sim-weak *(simulated)* | 4% (1/23) | 17% (2/12) |
| sim-mid@v1 *(simulated)* | 57% (13/23) | 58% (7/12) |
| sim-mid@v2 *(simulated)* | 65% (15/23) | 75% (9/12) |
| sim-strong *(simulated)* | 74% (17/23) | 83% (10/12) |

### By difficulty

| Model | easy | medium | hard |
|---|---|---|---|
| oracle *(simulated)* | 100% (11/11) | 100% (13/13) | 100% (11/11) |
| sim-weak *(simulated)* | 9% (1/11) | 15% (2/13) | 0% (0/11) |
| sim-mid@v1 *(simulated)* | 91% (10/11) | 46% (6/13) | 36% (4/11) |
| sim-mid@v2 *(simulated)* | 100% (11/11) | 62% (8/13) | 45% (5/11) |
| sim-strong *(simulated)* | 82% (9/11) | 69% (9/13) | 82% (9/11) |

### By task family

| Model | bar_chart | cache | intervals | islands | rle | rolling | shape_count | tokens |
|---|---|---|---|---|---|---|---|---|
| oracle *(simulated)* | 100% (6/6) | 100% (3/3) | 100% (4/4) | 100% (3/3) | 100% (4/4) | 100% (6/6) | 100% (6/6) | 100% (3/3) |
| sim-weak *(simulated)* | 17% (1/6) | 0% (0/3) | 0% (0/4) | 0% (0/3) | 0% (0/4) | 17% (1/6) | 17% (1/6) | 0% (0/3) |
| sim-mid@v1 *(simulated)* | 33% (2/6) | 67% (2/3) | 25% (1/4) | 67% (2/3) | 100% (4/4) | 50% (3/6) | 83% (5/6) | 33% (1/3) |
| sim-mid@v2 *(simulated)* | 50% (3/6) | 100% (3/3) | 50% (2/4) | 67% (2/3) | 100% (4/4) | 50% (3/6) | 100% (6/6) | 33% (1/3) |
| sim-strong *(simulated)* | 83% (5/6) | 100% (3/3) | 75% (3/4) | 67% (2/3) | 75% (3/4) | 67% (4/6) | 83% (5/6) | 67% (2/3) |

## 3. Regression results

**sim-mid@v1 → sim-mid@v2**: accuracy 57% → 69%; 0 regression(s) (pass→fail), 4 improvement(s) (fail→pass).

## 4. Failure analysis

| Model | Failure mode | Count |
|---|---|---|
| sim-mid@v1 | missing_or_wrong_api | 3 |
| sim-mid@v1 | syntax_error | 1 |
| sim-mid@v1 | wrong_output | 11 |
| sim-mid@v2 | missing_or_wrong_api | 2 |
| sim-mid@v2 | syntax_error | 1 |
| sim-mid@v2 | wrong_output | 8 |
| sim-strong | wrong_output | 8 |
| sim-weak | syntax_error | 3 |
| sim-weak | wrong_output | 29 |

### Sample failures

- `sim-weak` on `CTF-ROLL-9f9575b7` (hard): **wrong_output** — E   assert [0] == []
- `sim-weak` on `CTF-ROLL-60f4d8b2` (easy): **wrong_output** — E   assert [0] == []
- `sim-mid@v1` on `CTF-ROLL-9f9575b7` (hard): **wrong_output** — E   assert [0] == []
- `sim-mid@v1` on `CTF-CACH-ca7cdf02` (hard): **missing_or_wrong_api** — E   AttributeError: module 'solution' has no attribute 'TTLCache'
- `sim-mid@v2` on `CTF-ROLL-9f9575b7` (hard): **syntax_error** — E   SyntaxError: invalid syntax
- `sim-mid@v2` on `CTF-TOKE-92b851b2` (medium): **wrong_output** — E   assert [0] == []
- `sim-strong` on `CTF-ROLL-9f9575b7` (hard): **wrong_output** — E   assert [0] == []
- `sim-strong` on `CTF-ROLL-af6aaaab` (medium): **wrong_output** — E   assert [0] == []

### Rejected tasks (excluded from evaluation)

- `CTF-INTE-0c27a8f5`: REJECTED: reference solution fails its own tests

> `sim-*` and `oracle` are simulated models used to exercise the pipeline offline; run with `--models claude` for real numbers.
