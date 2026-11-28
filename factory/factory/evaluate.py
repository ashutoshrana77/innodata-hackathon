import os
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
from .models import get_model, check_answer
from .sandbox import run_pytest, classify_failure


def _eval_one(model, t, root):
    try:
        if t["type"] == "coding":
            code = model.solve_code(t)
            ok, detail = (False, "no code returned") if not code else run_pytest(code, t["tests"])
        else:
            got = model.solve_vision(t, os.path.join(root, t["task_id"], "image.png"))
            ok, detail = check_answer(t["reference_answer"], got), f"answered {got!r}, expected {t['reference_answer']!r}"
    except Exception as e:                                  # API / adapter errors count as failures, never crash the run
        ok, detail = False, f"adapter error: {e}"
    return dict(model=model.name, simulated=model.simulated, task_id=t["task_id"], type=t["type"], family=t["family"],
                difficulty=t["difficulty"], passed=ok, failure=None if ok else classify_failure(detail),
                detail="" if ok else detail.splitlines()[0][:140] if detail else "")


def evaluate(models, tasks, root, workers=4):
    jobs = [(get_model(m), t) for m in models for t in tasks]
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda j: _eval_one(j[0], j[1], root), jobs))


def accuracy(results, key):
    agg = defaultdict(lambda: [0, 0])
    for r in results:
        k = (r["model"], r[key]) if isinstance(key, str) else (r["model"],)
        agg[k][0] += r["passed"]
        agg[k][1] += 1
    return {k: (p, n, p / n) for k, (p, n) in agg.items()}


def regression(results, old, new):
    """Compare two versions of the same model on identical validated tasks."""
    a = {r["task_id"]: r["passed"] for r in results if r["model"] == old}
    b = {r["task_id"]: r["passed"] for r in results if r["model"] == new}
    reg = sorted(t for t in a if a[t] and not b.get(t, True))
    fix = sorted(t for t in a if not a[t] and b.get(t, False))
    return dict(old=old, new=new, regressions=reg, improvements=fix,
                acc_old=sum(a.values()) / max(len(a), 1), acc_new=sum(b.values()) / max(len(b), 1))
