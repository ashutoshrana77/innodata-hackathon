import html, json
from collections import Counter
from .evaluate import accuracy


def _pct(x): return f"{100 * x:.0f}%"


def build_report(meta, tasks, results, regs, out_dir):
    models = list(dict.fromkeys(r["model"] for r in results))
    sim = {r["model"]: r["simulated"] for r in results}
    validated = [t for t in tasks if t["validation_status"] == "VALIDATED"]
    rejected = [t for t in tasks if t["validation_status"] != "VALIDATED"]
    by_model, by_type = accuracy(results, None), accuracy(results, "type")
    by_diff, by_fam = accuracy(results, "difficulty"), accuracy(results, "family")
    fails = Counter((r["model"], r["failure"]) for r in results if not r["passed"])

    def table(title, agg, cols):
        rows = ["| Model | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
        for m in models:
            cells = []
            for c in cols:
                v = agg.get((m, c))
                cells.append(f"{_pct(v[2])} ({v[0]}/{v[1]})" if v else "–")
            rows.append(f"| {m}{' *(simulated)*' if sim[m] else ''} | " + " | ".join(cells) + " |")
        return f"### {title}\n\n" + "\n".join(rows) + "\n"

    md = [f"# Evaluation Report\n",
          f"*Run `{meta['run_id']}` · seed {meta['seed']} · {len(tasks)} tasks generated, {len(validated)} validated, {len(rejected)} rejected*\n",
          "## 1. Task generation & validation\n",
          "| Task | Type | Family | Difficulty | Tests | Status |", "|---|---|---|---|---|---|"]
    for t in tasks:
        md.append(f"| `{t['task_id']}` | {t['type']} | {t['family']} | {t['difficulty']} | {t['n_tests']} | {t['validation_status']} |")
    md.append(f"\nFactory determinism check (same seed regenerates byte-identical tasks): **{meta['determinism']}**\n")
    md += ["## 2. Accuracy\n", "| Model | Overall |", "|---|---|"]
    for m in models:
        v = by_model[(m,)]
        md.append(f"| {m}{' *(simulated)*' if sim[m] else ''} | **{_pct(v[2])}** ({v[0]}/{v[1]}) |")
    md += ["", table("By task type", by_type, ["coding", "multimodal"]), table("By difficulty", by_diff, ["easy", "medium", "hard"]),
           table("By task family", by_fam, sorted({r["family"] for r in results}))]
    md.append("## 3. Regression results\n")
    if not regs:
        md.append("No model-version pairs supplied.\n")
    for g in regs:
        md.append(f"**{g['old']} → {g['new']}**: accuracy {_pct(g['acc_old'])} → {_pct(g['acc_new'])}; "
                  f"{len(g['regressions'])} regression(s) (pass→fail), {len(g['improvements'])} improvement(s) (fail→pass).")
        if g["regressions"]:
            md.append("Regressed tasks: " + ", ".join(f"`{x}`" for x in g["regressions"]))
        md.append("")
    md.append("## 4. Failure analysis\n")
    md += ["| Model | Failure mode | Count |", "|---|---|---|"] + [f"| {m} | {k} | {c} |" for (m, k), c in sorted(fails.items())]
    md.append("\n### Sample failures\n")
    shown = Counter()
    for r in results:
        if not r["passed"] and shown[r["model"]] < 2:
            shown[r["model"]] += 1
            md.append(f"- `{r['model']}` on `{r['task_id']}` ({r['difficulty']}): **{r['failure']}** — {r['detail']}")
    if rejected:
        md.append("\n### Rejected tasks (excluded from evaluation)\n")
        md += [f"- `{t['task_id']}`: {t['validation_status']}" for t in rejected]
    md.append("\n> `sim-*` and `oracle` are simulated models used to exercise the pipeline offline; run with `--models claude` for real numbers.\n")
    text = "\n".join(md)
    open(f"{out_dir}/report.md", "w").write(text)
    json.dump(dict(meta=meta, results=results, regressions=regs), open(f"{out_dir}/results.json", "w"), indent=2)
    _html(meta, tasks, models, sim, by_model, by_type, by_diff, regs, fails, rejected, out_dir)
    return text


def _html(meta, tasks, models, sim, by_model, by_type, by_diff, regs, fails, rejected, out_dir):
    def bar(p): return f'<div class="bar"><span style="width:{100 * p:.0f}%"></span><b>{100 * p:.0f}%</b></div>'
    rows = "".join(f"<tr><td>{html.escape(m)}{' <i>sim</i>' if sim[m] else ''}</td><td>{bar(by_model[(m,)][2])}</td>"
                   + "".join(f"<td>{bar(by_type[(m, c)][2]) if (m, c) in by_type else '–'}</td>" for c in ("coding", "multimodal"))
                   + "".join(f"<td>{bar(by_diff[(m, c)][2]) if (m, c) in by_diff else '–'}</td>" for c in ("easy", "medium", "hard")) + "</tr>"
                   for m in models)
    trows = "".join(f"<tr><td>{t['task_id']}</td><td>{t['type']}</td><td>{t['family']}</td><td>{t['difficulty']}</td><td>{t['n_tests']}</td>"
                    f"<td class='{'ok' if t['validation_status'] == 'VALIDATED' else 'bad'}'>{html.escape(t['validation_status'])}</td>"
                    f"<td>{'<img src=tasks/%s/image.png height=40>' % t['task_id'] if t['synthetic_image'] else ''}</td></tr>" for t in tasks)
    reg = "".join(f"<p><b>{g['old']} → {g['new']}</b>: {100 * g['acc_old']:.0f}% → {100 * g['acc_new']:.0f}% · "
                  f"<span class=bad>{len(g['regressions'])} regressions</span> · <span class=ok>{len(g['improvements'])} improvements</span></p>" for g in regs)
    fl = "".join(f"<tr><td>{m}</td><td>{k}</td><td>{c}</td></tr>" for (m, k), c in sorted(fails.items()))
    open(f"{out_dir}/dashboard.html", "w").write(f"""<!doctype html><meta charset=utf-8><title>Coding Task Factory</title>
<style>body{{font:15px system-ui;margin:2rem auto;max-width:1100px;color:#1a1a1a}}h1{{margin-bottom:0}}h2{{margin-top:2rem;border-bottom:2px solid #e87722}}
table{{border-collapse:collapse;width:100%}}td,th{{padding:6px 10px;border-bottom:1px solid #ddd;text-align:left}}th{{background:#0a2a4a;color:#fff}}
.bar{{position:relative;background:#eee;height:20px;min-width:90px}}.bar span{{position:absolute;inset:0 auto 0 0;background:#2a7bbf}}.bar b{{position:relative;font-size:12px;padding-left:6px;color:#000}}
.ok{{color:#0a7a2f;font-weight:600}}.bad{{color:#c0261b;font-weight:600}}.sub{{color:#666}}</style>
<h1>Coding Task Factory</h1><p class=sub>run {meta['run_id']} · seed {meta['seed']} · determinism check: <b>{meta['determinism']}</b></p>
<h2>Accuracy</h2><table><tr><th>Model</th><th>Overall</th><th>Coding</th><th>Multimodal</th><th>Easy</th><th>Medium</th><th>Hard</th></tr>{rows}</table>
<h2>Regression</h2>{reg or 'n/a'}<h2>Failure analysis</h2><table><tr><th>Model</th><th>Mode</th><th>Count</th></tr>{fl}</table>
<h2>Task packages</h2><table><tr><th>ID</th><th>Type</th><th>Family</th><th>Difficulty</th><th>Tests</th><th>Status</th><th>Image</th></tr>{trows}</table>
<p class=sub>sim = simulated model used to exercise the pipeline offline.</p>""")
