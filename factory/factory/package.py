import json, os
from .common import sha


def save_package(task, root):
    d = os.path.join(root, task["task_id"])
    os.makedirs(d, exist_ok=True)
    img = task.pop("_image", None)
    if img is not None:
        img.save(os.path.join(d, "image.png"))
    if task["reference_code"]:
        open(os.path.join(d, "solution_reference.py"), "w").write(task["reference_code"])
        open(os.path.join(d, "test_solution.py"), "w").write(task["tests"])
    open(os.path.join(d, "requirement.md"), "w").write(task["requirement"])
    json.dump(task, open(os.path.join(d, "task.json"), "w"), indent=2)
    return d


def manifest(tasks):
    """Content hash per task: used for factory-level regression (same seed => byte-identical tasks)."""
    return {t["task_id"]: sha((t["reference_code"] or "") + t["tests"] + t["requirement"] + str(t["reference_answer"]))
            for t in tasks}
