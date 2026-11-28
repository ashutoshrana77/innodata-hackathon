"""Validation gate. A task is only released if ALL checks pass; anything else is REJECTED and excluded from evaluation."""
import os
from PIL import Image
from .sandbox import run_pytest
from .vision import VISION_FAMILIES
from .common import CANARY


def _stub(task):
    """Deliberately useless solution: a good test-suite MUST fail on it (guards against vacuous tests)."""
    if task["kind"] == "class":
        return f"class {task['entrypoint']}:\n    def __init__(self, *a, **k): pass\n"
    return f"def {task['entrypoint']}(*a, **k):\n    return None\n"


def validate_task(task, pkg_dir):
    log = []
    if task["type"] == "coding":
        ok, out = run_pytest(task["reference_code"], task["tests"])
        log.append(("reference passes all tests", ok))
        if not ok:
            return "REJECTED: reference solution fails its own tests", log + [("detail", out)]
        sok, _ = run_pytest(_stub(task), task["tests"])
        log.append(("tests fail on stub (non-vacuous)", not sok))
        if sok:
            return "REJECTED: tests accept a stub solution", log
        log.append(("canary present", CANARY in task["tests"]))
        log.append(("requirement self-contained (example + signature)", "Example" in task["requirement"] and task["entrypoint"] in task["requirement"]))
    else:
        img = Image.open(os.path.join(pkg_dir, "image.png")).convert("RGB")
        derived = VISION_FAMILIES[task["family"]][1](img, task["params"], task["requirement"])
        match = derived == task["reference_answer"]
        log.append((f"pixel verifier re-derives answer ({derived} vs {task['reference_answer']})", match))
        if not match:
            return "REJECTED: pixel-derived answer disagrees with reference answer", log
    return "VALIDATED", log
