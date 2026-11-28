"""Model adapters. `oracle` and `sim-*` are SIMULATED models used to demo/regress the pipeline offline and for free.
`claude` calls the real Anthropic API (needs `pip install anthropic` and ANTHROPIC_API_KEY)."""
import base64, hashlib, os, re

SKILL = {"weak": .35, "mid": .60, "strong": .85}
PENALTY = {"easy": 0.0, "medium": .10, "hard": .25}


def _u(*parts):
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:12], 16) / 16 ** 12


def extract_code(text):
    m = re.findall(r"```(?:python)?\n(.*?)```", text, re.S)
    return m[-1] if m else ""


class Oracle:
    simulated = True

    def __init__(self, name="oracle"): self.name = name

    def solve_code(self, t): return t["reference_code"]

    def solve_vision(self, t, img_path): return t["reference_answer"]


class Simulated(Oracle):
    """name: sim-<weak|mid|strong>[@vN]. Later versions are a bit better and re-roll ~15% of outcomes,
    which produces realistic regressions (pass->fail) as well as improvements between versions."""

    def __init__(self, name):
        self.name = name
        base = name[4:].split("@")[0]
        self.version = int(name.split("@v")[1]) if "@v" in name else 1
        self.base = base
        self.skill = SKILL[base] + .08 * (self.version - 1)

    def _correct(self, t):
        u = _u(self.base, t["task_id"])
        if self.version > 1 and _u(self.name, "reroll", t["task_id"]) < .15:
            u = _u(self.name, "fresh", t["task_id"])
        return u < max(0.02, self.skill - PENALTY[t["difficulty"]])

    def solve_code(self, t):
        if self._correct(t):
            return t["reference_code"]
        r, ref, fn = _u(self.name, "mode", t["task_id"]), t["reference_code"], t["entrypoint"]
        if r < .2:
            return ref[: len(ref) // 2] + "\n  def broken(:\n"                      # syntax error
        if r < .35:
            return ref.replace("def ", "def _unused_", 1) if t["kind"] == "function" else "class Nope: pass\n"  # wrong API
        if t["kind"] == "class":
            return ref.replace(">= self.ttl", "> self.ttl")                           # off-by-one on TTL boundary
        return ref + (f"\n_orig = {fn}\ndef {fn}(*a, **k):\n    r = _orig(*a, **k)\n    if isinstance(r, list):\n        return r[:-1] if r else [0]\n"
                      "    if isinstance(r, int):\n        return r + 1\n    return None\n")

    def solve_vision(self, t, img_path):
        if self._correct(t):
            return t["reference_answer"]
        a = t["reference_answer"]
        return str(int(a) + (1 if _u(self.name, "d", t["task_id"]) < .5 else -1)) if a.lstrip("-").isdigit() else "Jan" if a != "Jan" else "Feb"


class Claude(Oracle):
    simulated = False

    def __init__(self, model=None):
        import anthropic
        self.client = anthropic.Anthropic()
        self.model = model or os.environ.get("CTF_ANTHROPIC_MODEL", "claude-sonnet-5-5")
        self.name = f"claude:{self.model}"

    def _ask(self, content):
        r = self.client.messages.create(model=self.model, max_tokens=2000, messages=[{"role": "user", "content": content}])
        return "".join(b.text for b in r.content if b.type == "text")

    def solve_code(self, t): return extract_code(self._ask(t["requirement"]))

    def solve_vision(self, t, img_path):
        b64 = base64.b64encode(open(img_path, "rb").read()).decode()
        out = self._ask([{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": b64}},
                         {"type": "text", "text": t["requirement"]}])
        return out.strip().splitlines()[-1] if out.strip() else ""


def get_model(name):
    if name == "oracle": return Oracle()
    if name.startswith("sim-"): return Simulated(name)
    if name.startswith("claude"): return Claude(name.split(":", 1)[1] if ":" in name else None)
    raise ValueError(f"unknown model {name}")


def check_answer(ref, got):
    norm = lambda s: re.sub(r"[\s.]+$", "", str(s).strip().lower())
    if ref.lstrip("-").isdigit():
        nums = re.findall(r"-?\d+", str(got))
        return bool(nums) and nums[-1] == ref
    return norm(ref) == norm(got)
