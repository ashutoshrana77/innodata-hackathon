#!/usr/bin/env python3
"""Coding Task Factory CLI.   python cli.py run --coding 12 --vision 6 --seed 2026"""
import argparse, json, os, shutil, time
from concurrent.futures import ThreadPoolExecutor
from factory.families import generate_coding
from factory.vision import generate_vision
from factory.package import save_package, manifest
from factory.validate import validate_task
from factory.evaluate import evaluate, regression
from factory.report import build_report


def generate(n_code, n_vis, seed, root, inject_fault=False):
    seen = set()
    tasks = generate_coding(n_code, seed, seen) + generate_vision(n_vis, seed, seen)
    if inject_fault:                                    # demo: prove the validation gate rejects a bad task
        t = next(t for t in tasks if t["type"] == "coding" and t["kind"] == "function")
        t["reference_code"] += f"\n_o = {t['entrypoint']}\ndef {t['entrypoint']}(*a, **k):\n    return None\n"
    return tasks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "generate", "check-determinism"])
    ap.add_argument("--coding", type=int, default=24)
    ap.add_argument("--vision", type=int, default=12)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--models", nargs="+", default=["oracle", "sim-weak", "sim-mid@v1", "sim-mid@v2", "sim-strong"])
    ap.add_argument("--out", default="out")
    ap.add_argument("--inject-fault", action="store_true", help="corrupt one reference solution to demo rejection")
    a = ap.parse_args()

    if a.cmd == "check-determinism":
        m1 = manifest(generate(a.coding, a.vision, a.seed, a.out))
        m2 = manifest(generate(a.coding, a.vision, a.seed, a.out))
        print("DETERMINISTIC" if m1 == m2 else "MISMATCH"); return

    shutil.rmtree(a.out, ignore_errors=True)
    root = os.path.join(a.out, "tasks")
    os.makedirs(root)
    t0 = time.time()
    tasks = generate(a.coding, a.vision, a.seed, root, a.inject_fault)
    m1 = manifest(tasks)
    print(f"[1/4] generated {len(tasks)} tasks ({a.coding} coding, {a.vision} multimodal)")
    for t in tasks:
        save_package(t, root)
    with ThreadPoolExecutor(4) as ex:
        verdicts = list(ex.map(lambda t: validate_task(t, os.path.join(root, t["task_id"])), tasks))
    vlog = {}
    for t, (status, log) in zip(tasks, verdicts):
        t["validation_status"] = status
        vlog[t["task_id"]] = [dict(check=c, passed=p) for c, p in log]
        json.dump(t, open(os.path.join(root, t["task_id"], "task.json"), "w"), indent=2)
    json.dump(vlog, open(os.path.join(a.out, "validation_log.json"), "w"), indent=2)
    good = [t for t in tasks if t["validation_status"] == "VALIDATED"]
    print(f"[2/4] validation: {len(good)} validated, {len(tasks) - len(good)} rejected")
    for t in tasks:
        if t["validation_status"] != "VALIDATED":
            print("      ", t["task_id"], t["validation_status"])
    with open(os.path.join(a.out, "tasks.jsonl"), "w") as f:
        for t in good:
            f.write(json.dumps(t) + "\n")
    if a.cmd == "generate":
        return
    results = evaluate(a.models, good, root)
    print(f"[3/4] evaluated {len(a.models)} model(s) on {len(good)} tasks")
    regs = []
    for m in a.models:
        if m.endswith("@v2") and m.replace("@v2", "@v1") in a.models:
            regs.append(regression(results, m.replace("@v2", "@v1"), m))
    m2 = manifest(generate(a.coding, a.vision, a.seed, root, a.inject_fault))
    meta = dict(run_id=time.strftime("%Y%m%d-%H%M%S"), seed=a.seed, elapsed_s=round(time.time() - t0, 1),
                determinism="PASS (identical hashes on regeneration)" if m1 == m2 else "FAIL")
    build_report(meta, tasks, results, regs, a.out)
    print(f"[4/4] report -> {a.out}/report.md, {a.out}/dashboard.html  ({meta['elapsed_s']}s)")


if __name__ == "__main__":
    main()
