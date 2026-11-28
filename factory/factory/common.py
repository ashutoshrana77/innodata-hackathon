import hashlib

# Canary string embedded in every artefact. If a model can reproduce it, the data leaked into training.
CANARY = "CTF-CANARY-7f3a9c1e-4b2d-4c8e-9a10-benchmark-data-do-not-train-on-this"
DIFFS = ("easy", "medium", "hard")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()
