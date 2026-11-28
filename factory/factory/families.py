"""Procedural coding-task families. Every task is parameterised by a seed, so each release of the benchmark
is fresh (anti-leakage) yet fully reproducible (regression-friendly). Reference code is the ground truth;
tests are generated FROM the reference so spec, code and tests can never drift apart."""
import copy, random, re
from .common import CANARY, DIFFS, sha


def _load(ref, name):
    ns = {}
    exec(ref, ns)
    return ns[name]


def _blocks(ref, fn, cases, prefix=""):
    f = _load(ref, fn)
    out = []
    for i, args in enumerate(cases):
        exp = f(*copy.deepcopy(args))
        out.append(f"def test_{prefix}case_{i}():\n    assert solution.{fn}(*copy.deepcopy({args!r})) == {exp!r}\n")
    return out


def _header():
    return f'"""{CANARY}"""\nimport copy\nimport solution\n\n'


def _example(ref, fn, cases):
    f = _load(ref, fn)
    best = None
    for args in cases:
        exp = f(*copy.deepcopy(args))
        if exp in ([], 0, "", None):
            continue
        if best is None or len(repr(args)) < len(repr(best[0])):
            best = (args, exp)
    if best is None:
        best = (cases[0], f(*copy.deepcopy(cases[0])))
    return f"`{fn}({', '.join(repr(a) for a in best[0])})` returns `{best[1]!r}`"


# ---------------------------------------------------------------- family 1: rolling window
def fam_rolling(rng, diff):
    stat = rng.choice(["sum", "max", "min", "range"])
    k = rng.randint(2, 4) + DIFFS.index(diff)
    clamp = diff != "easy"
    step = rng.randint(2, 3) if diff == "hard" else 1
    fn = f"rolling_{stat}"
    agg = {"sum": "sum(w)", "max": "max(w)", "min": "min(w)", "range": "max(w) - min(w)"}[stat]
    desc = {"sum": "sum", "max": "maximum", "min": "minimum", "range": "difference between the maximum and the minimum"}[stat]
    pre = "    v = [x if x >= 0 else 0 for x in values]\n" if clamp else "    v = list(values)\n"
    ref = (f"def {fn}(values):\n{pre}    out = []\n    for i in range(0, len(v) - {k} + 1, {step}):\n"
           f"        w = v[i:i + {k}]\n        out.append({agg})\n    return out\n")
    spec = (f"Implement `{fn}(values: list[int]) -> list[int]`.\n\nSlide a window of exactly **{k}** elements over `values`, "
            f"starting at index 0 and advancing by **{step}** each time. Only full windows count (a window may not run past the end). "
            f"For each window return the {desc} of its elements.")
    if clamp:
        spec += " Negative numbers must be treated as 0 before aggregating (do not modify the input list)."
    spec += " Return the results in order; return `[]` when no full window fits."
    cases = []
    for n in [0, k - 1, k, k + 1] + [rng.randint(k, 16) for _ in range(5)]:
        cases.append(([rng.randint(-9, 20) for _ in range(n)],))
    tests = _header() + "\n".join(_blocks(ref, fn, cases))
    return dict(entrypoint=fn, kind="function", spec=spec, ref=ref, tests=tests, example=_example(ref, fn, cases),
                params=dict(stat=stat, k=k, clamp=clamp, step=step))


# ---------------------------------------------------------------- family 2: interval merging
def fam_intervals(rng, diff):
    gap = rng.randint(0, 6) + (1 if diff != "easy" else 0)
    counted = diff == "hard"
    fn = "coalesce_ranges" if counted else "merge_ranges"
    if counted:
        body = ("    out = []\n    for s, e in sorted(intervals):\n"
                f"        if out and s - out[-1][1] <= {gap}:\n            out[-1][1] = max(out[-1][1], e)\n            out[-1][2] += 1\n"
                "        else:\n            out.append([s, e, 1])\n    return [tuple(x) for x in out]\n")
    else:
        body = ("    out = []\n    for s, e in sorted(intervals):\n"
                f"        if out and s - out[-1][1] <= {gap}:\n            out[-1][1] = max(out[-1][1], e)\n"
                "        else:\n            out.append([s, e])\n    return [tuple(x) for x in out]\n")
    ref = f"def {fn}(intervals):\n{body}"
    spec = (f"Implement `{fn}(intervals: list[tuple[int, int]]) -> list[tuple]`.\n\nEach interval is a closed integer range "
            f"`(start, end)` with `start <= end`. The input is unsorted and may contain duplicates/overlaps. Process intervals in order of start and merge an "
            f"interval into the current merged range when `start - merged_end <= {gap}`. The merged end is the maximum end seen.")
    spec += (" Return a list of tuples `(start, end, count)` sorted by start, where `count` is the number of original intervals absorbed."
             if counted else " Return a list of `(start, end)` tuples sorted by start.")
    cases = []
    for n in [0, 1, 2] + [rng.randint(3, 9) for _ in range(6)]:
        iv = []
        for _ in range(n):
            s = rng.randint(0, 30)
            iv.append((s, s + rng.randint(0, 6)))
        cases.append((iv,))
    tests = _header() + "\n".join(_blocks(ref, fn, cases))
    return dict(entrypoint=fn, kind="function", spec=spec, ref=ref, tests=tests, example=_example(ref, fn, cases),
                params=dict(gap=gap, counted=counted))


# ---------------------------------------------------------------- family 3: tokenizer / counts
def fam_tokens(rng, diff):
    delims = rng.sample([",", ";", "|", ":", "/", " ", "-"], 2 + DIFFS.index(diff))
    pattern = "[" + "".join(re.escape(d) for d in delims) + "]+"
    m = rng.randint(2, 3)
    nodigit = diff == "hard"
    ref = ("import re\n\n_SPLIT = re.compile(%r)\n\ndef token_counts(text):\n    counts = {}\n    for p in _SPLIT.split(text):\n"
           "        t = p.lower()\n        if len(t) < %d:\n            continue\n" % (pattern, m))
    if nodigit:
        ref += "        if t.isdigit():\n            continue\n"
    ref += "        counts[t] = counts.get(t, 0) + 1\n    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))\n"
    spec = (f"Implement `token_counts(text: str) -> list[tuple[str, int]]`.\n\nSplit `text` on runs of any of these delimiter characters: "
            f"{' '.join(repr(d) for d in delims)}. Lower-case each token and discard tokens shorter than **{m}** characters.")
    if nodigit:
        spec += " Also discard tokens made only of digits."
    spec += " Return `(token, count)` pairs sorted by count descending, then token ascending."
    syl = ["ka", "ro", "mi", "ten", "lu", "sa", "vo", "pri", "da", "ne"]
    pool = ["".join(rng.sample(syl, rng.randint(1, 3))) for _ in range(6)] + ["7", "42", "x"]
    cases = [("",), (rng.choice(delims),)]
    for _ in range(7):
        words = [rng.choice(pool) for _ in range(rng.randint(1, 10))]
        words = [w.upper() if rng.random() < .25 else w for w in words]
        text = rng.choice(delims) * rng.randint(0, 2)
        for w in words:
            text += w + rng.choice(delims) * rng.randint(1, 3)
        cases.append((text,))
    tests = _header() + "\n".join(_blocks(ref, "token_counts", cases))
    return dict(entrypoint="token_counts", kind="function", spec=spec, ref=ref, tests=tests,
                example=_example(ref, "token_counts", cases), params=dict(delims="".join(delims), m=m, nodigit=nodigit))


# ---------------------------------------------------------------- family 4: TTL cache (stateful class)
def fam_cache(rng, diff):
    cap = 2 + DIFFS.index(diff) + rng.randint(0, 1)
    ttl = rng.randint(3, 8)
    policy = rng.choice(["lru", "fifo"])
    touch = "        del self._d[key]\n        self._d[key] = (value, t)\n" if policy == "lru" else ""
    ref = ("class TTLCache:\n    def __init__(self, capacity, ttl):\n        self.capacity = capacity\n        self.ttl = ttl\n"
           "        self._d = {}  # key -> (value, stored_at); dict order = eviction order\n\n"
           "    def _purge(self, now):\n        for k in [k for k, (v, t) in self._d.items() if now - t >= self.ttl]:\n            del self._d[k]\n\n"
           "    def put(self, key, value, now):\n        self._purge(now)\n        if key in self._d:\n            del self._d[key]\n"
           "        elif len(self._d) >= self.capacity:\n            del self._d[next(iter(self._d))]\n        self._d[key] = (value, now)\n\n"
           "    def get(self, key, now):\n        self._purge(now)\n        if key not in self._d:\n            return None\n"
           "        value, t = self._d[key]\n" + touch + "        return value\n\n"
           "    def size(self, now):\n        self._purge(now)\n        return len(self._d)\n")
    order = ("least recently used entry, where both `put` and a successful `get` count as a use"
             if policy == "lru" else "oldest entry by insertion/update time (a `get` does NOT change the order)")
    spec = (f"Implement a class `TTLCache(capacity: int, ttl: int)` with methods `put(key, value, now)`, `get(key, now)` and `size(now)`. "
            f"`now` is an integer timestamp supplied by the caller and never decreases. Rules:\n\n"
            f"1. An entry stored at time `t` is expired as soon as `now - t >= ttl` (it disappears exactly at `t + ttl`). Every method first drops expired entries.\n"
            f"2. `put` on an existing key replaces the value, resets its timestamp and makes it the newest entry.\n"
            f"3. `put` of a new key when the cache already holds `capacity` live entries first evicts the {order}.\n"
            f"4. `get` returns the value or `None`; it never extends the TTL.\n5. `size` returns the number of live entries.\n\n"
            f"This task uses `capacity={cap}`, `ttl={ttl}`.")

    def script(n):
        ops, t = [], 0
        for _ in range(n):
            t += rng.choice([0, 1, 1, 2, ttl - 1, ttl, ttl])
            r = rng.random()
            k = rng.choice("abcde")
            ops.append(("put", k, rng.randint(0, 99), t) if r < .55 else ("get", k, None, t) if r < .9 else ("size", None, None, t))
        return ops

    keys = list("pqrstu")[:cap + 1]
    scripts = {
        "boundary": [("put", "a", 1, 0), ("get", "a", None, ttl - 1), ("get", "a", None, ttl), ("put", "b", 2, ttl), ("size", None, None, ttl)],
        "eviction": [("put", k, i, 0) for i, k in enumerate(keys[:cap])] + [("get", keys[0], None, 0), ("put", keys[cap], 9, 0)]
                    + [("get", k, None, 0) for k in keys] + [("size", None, None, 0)],
        "random_1": script(25), "random_2": script(25), "random_3": script(40)}
    ns = {}
    exec(ref, ns)

    def play(cls, ops):
        c, got = cls(cap, ttl), []
        for op, k, v, now in ops:
            got.append(c.put(k, v, now) if op == "put" else c.get(k, now) if op == "get" else c.size(now))
        return got

    tests = _header() + (
        "def _play(ops):\n    c = solution.TTLCache(%d, %d)\n    got = []\n    for op, k, v, now in ops:\n"
        "        if op == 'put':\n            got.append(c.put(k, v, now))\n        elif op == 'get':\n            got.append(c.get(k, now))\n"
        "        else:\n            got.append(c.size(now))\n    return got\n\n" % (cap, ttl))
    for name, ops in scripts.items():
        tests += f"def test_{name}():\n    assert _play({ops!r}) == {play(ns['TTLCache'], ops)!r}\n\n"
    example = f"with `capacity={cap}, ttl={ttl}`: `put('a', 1, 0)` then `get('a', {ttl - 1})` returns `1`, but `get('a', {ttl})` returns `None`"
    return dict(entrypoint="TTLCache", kind="class", spec=spec, ref=ref, tests=tests, example=example,
                params=dict(cap=cap, ttl=ttl, policy=policy))


# ---------------------------------------------------------------- family 5: run-length encoding
def fam_rle(rng, diff):
    t = rng.randint(2, 5)
    both = diff == "hard"
    cc = rng.choice([True, False])                      # True: "x4"  False: "4x"
    emit = "s[i] + str(n)" if cc else "str(n) + s[i]"
    ref = ("import re\n\ndef rle_encode(s):\n    out, i = [], 0\n    while i < len(s):\n        j = i\n        while j < len(s) and s[j] == s[i]:\n"
           f"            j += 1\n        n = j - i\n        out.append({emit} if n >= {t} else s[i] * n)\n        i = j\n    return ''.join(out)\n")
    if both:
        rx, grp = (r"([A-Za-z])(\d*)", "ch, n") if cc else (r"(\d*)([A-Za-z])", "n, ch")
        ref += f"\ndef rle_decode(s):\n    return ''.join(ch * (int(n) if n else 1) for {grp} in re.findall(r'{rx}', s))\n"
    shown = "x%d" % t if cc else "%dx" % t
    spec = (f"Implement `rle_encode(s: str) -> str`. Inputs contain only ASCII letters. Replace every maximal run of the same character whose length is "
            f"**at least {t}** with the run length (decimal) {'after' if cc else 'before'} the character (e.g. a run of {t} `x` becomes `{shown}`). "
            f"Runs shorter than {t} are copied unchanged.")
    if both:
        spec += " Also implement `rle_decode(s: str) -> str`, the exact inverse (`rle_decode(rle_encode(x)) == x`)."
    strings = [""]
    for _ in range(8):
        s, prev = "", ""
        for _ in range(rng.randint(1, 8)):
            c = rng.choice([x for x in "abcxyz" if x != prev])
            s += c * rng.randint(1, 6)
            prev = c
        strings.append(s)
    cases = [(x,) for x in strings]
    blocks = _blocks(ref, "rle_encode", cases, "enc_")
    if both:
        enc = _load(ref, "rle_encode")
        blocks += _blocks(ref, "rle_decode", [(enc(x),) for x in strings], "dec_")
    tests = _header() + "\n".join(blocks)
    return dict(entrypoint="rle_encode", kind="function", spec=spec, ref=ref, tests=tests, example=_example(ref, "rle_encode", cases),
                params=dict(t=t, both=both, count_first=not cc))


# ---------------------------------------------------------------- family 6: islands in a grid
def fam_islands(rng, diff):
    diag = diff != "easy"
    m = rng.randint(1, 3) if diff != "easy" else 1
    sizes = diff == "hard"
    land, water = rng.choice("#@X"), rng.choice("._-")
    nb = "[(1, 0), (-1, 0), (0, 1), (0, -1)]" + (" + [(1, 1), (1, -1), (-1, 1), (-1, -1)]" if diag else "")
    fn = "island_sizes" if sizes else "count_islands"
    ret = "sorted(sizes, reverse=True)" if sizes else "len(sizes)"
    ref = (f"def {fn}(grid):\n    h = len(grid)\n    w = len(grid[0]) if h else 0\n    seen, sizes = set(), []\n    nbrs = {nb}\n"
           f"    for r in range(h):\n        for c in range(w):\n            if grid[r][c] == {land!r} and (r, c) not in seen:\n"
           "                stack, n = [(r, c)], 0\n                seen.add((r, c))\n                while stack:\n                    y, x = stack.pop()\n"
           "                    n += 1\n                    for dy, dx in nbrs:\n                        ny, nx = y + dy, x + dx\n"
           f"                        if 0 <= ny < h and 0 <= nx < w and grid[ny][nx] == {land!r} and (ny, nx) not in seen:\n"
           "                            seen.add((ny, nx))\n                            stack.append((ny, nx))\n"
           f"                if n >= {m}:\n                    sizes.append(n)\n    return {ret}\n")
    spec = (f"Implement `{fn}(grid: list[str]) -> {'list[int]' if sizes else 'int'}`.\n\n`grid` is a list of equal-length strings where `{land!r}` is land and `{water!r}` is water. "
            f"An island is a maximal set of land cells connected {'in 8 directions (including diagonals)' if diag else 'in 4 directions (no diagonals)'}. "
            f"Ignore islands with fewer than **{m}** cells. ")
    spec += "Return the sizes of the remaining islands sorted largest first." if sizes else "Return how many islands remain."
    cases = [([],), ([""],)]
    for _ in range(8):
        h, w = rng.randint(1, 7), rng.randint(1, 7)
        cases.append(([("".join(land if rng.random() < .42 else water for _ in range(w))) for _ in range(h)],))
    tests = _header() + "\n".join(_blocks(ref, fn, cases))
    return dict(entrypoint=fn, kind="function", spec=spec, ref=ref, tests=tests, example=_example(ref, fn, cases),
                params=dict(diag=diag, m=m, sizes=sizes, land=land, water=water))


FAMILIES = {"rolling": fam_rolling, "intervals": fam_intervals, "tokens": fam_tokens,
            "cache": fam_cache, "rle": fam_rle, "islands": fam_islands}

SUFFIX = ("\n\nReturn the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. "
          "Do not read files or use the network.")


def generate_coding(n, seed, seen=None):
    seen = set() if seen is None else seen
    master = random.Random(seed)
    combos = [(f, d) for f in FAMILIES for d in DIFFS]
    master.shuffle(combos)
    tasks = []
    for i in range(n):
        fam, diff = combos[i % len(combos)]
        for attempt in range(50):                       # uniqueness: never emit a duplicate task
            rng = random.Random(f"{seed}/{i}/{attempt}")
            t = FAMILIES[fam](rng, diff)
            fp = sha(fam + t["ref"] + t["spec"])
            if fp not in seen:
                seen.add(fp)
                break
        else:
            raise RuntimeError("could not produce a unique task")
        tasks.append(dict(
            task_id=f"CTF-{fam[:4].upper()}-{fp[:8]}", type="coding", family=fam, difficulty=diff,
            requirement=t["spec"] + f"\n\n**Example:** {t['example']}." + SUFFIX,
            entrypoint=t["entrypoint"], kind=t["kind"], reference_code=t["ref"], tests=t["tests"],
            synthetic_image=None, reference_answer=t["example"], validation_status="PENDING",
            params=t["params"], fingerprint=fp, seed=seed, n_tests=t["tests"].count("def test_")))
    return tasks
