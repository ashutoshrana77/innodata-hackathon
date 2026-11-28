"""Meta-tests: the factory is itself regression-tested.   pytest tests/ -q"""
import os, tempfile
from factory.families import generate_coding, FAMILIES
from factory.vision import generate_vision, VISION_FAMILIES
from factory.package import manifest, save_package
from factory.validate import validate_task
from factory.common import CANARY


def test_deterministic_for_same_seed():
    assert manifest(generate_coding(12, 5) + generate_vision(6, 5)) == manifest(generate_coding(12, 5) + generate_vision(6, 5))


def test_different_seed_gives_fresh_tasks():  # anti-leakage: new seed => (almost) no overlap with the previous release
    a = manifest(generate_coding(18, 1)).values()
    b = manifest(generate_coding(18, 2)).values()
    assert len(set(a) & set(b)) == 0


def test_no_duplicates_within_a_release():
    ts = generate_coding(40, 9) + generate_vision(20, 9)
    assert len({t["fingerprint"] for t in ts}) == len(ts)


def test_every_family_and_difficulty_validates():
    with tempfile.TemporaryDirectory() as root:
        for t in generate_coding(18, 3) + generate_vision(6, 3):
            d = save_package(t, root)
            status, _ = validate_task(t, d)
            assert status == "VALIDATED", (t["task_id"], status)


def test_validation_rejects_faulty_reference():
    t = generate_coding(1, 4)[0]
    t["reference_code"] += f"\ndef {t['entrypoint']}(*a, **k):\n    return None\n"
    with tempfile.TemporaryDirectory() as root:
        assert validate_task(t, save_package(t, root))[0].startswith("REJECTED")


def test_canary_and_selfcontained():
    for t in generate_coding(12, 6):
        assert CANARY in t["tests"] and "solution" in t["tests"] and "```python" in t["requirement"]
