"""Synthetic multimodal tasks. Images are rendered from random parameters, so the ground-truth answer is known by
construction AND is re-derived independently from the rendered pixels (pixel verifier) during validation."""
import random
from PIL import Image, ImageDraw, ImageFont
from .common import DIFFS, sha

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
BAR = (70, 130, 180)
COLORS = {"red": (220, 30, 30), "blue": (30, 60, 220), "green": (30, 160, 50), "orange": (240, 140, 20)}
S = 36  # shape bounding box


def _font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


# ------------------------------------------------------------------ bar charts
BX0, BW_TOTAL, BASE, PX_PER_UNIT = 90, 520, 340, 2


def _bar_centres(n):
    slot = BW_TOTAL / n
    return [int(BX0 + slot * i + slot / 2) for i in range(n)], int(slot * 0.55)


def gen_bar(rng, diff):
    n = {"easy": 3, "medium": 4, "hard": 6}[diff]
    start = rng.randint(0, 12 - n)
    labels = MONTHS[start:start + n]
    values = [v * 5 for v in rng.sample(range(1, 20), n)]
    show = diff == "easy"
    img = Image.new("RGB", (640, 400), "white")
    d = ImageDraw.Draw(img)
    f, fs = _font(18), _font(14)
    d.text((90, 20), "Units sold per month", fill="black", font=f)
    for g in range(0, 101, 20):                          # grid + y labels
        y = BASE - g * PX_PER_UNIT
        d.line([(BX0 - 10, y), (BX0 + BW_TOTAL, y)], fill=(215, 215, 215), width=1)
        d.text((50, y - 8), str(g), fill="black", font=fs)
    centres, bw = _bar_centres(n)
    for cx, lab, v in zip(centres, labels, values):
        d.rectangle([cx - bw // 2, BASE - v * PX_PER_UNIT, cx + bw // 2, BASE - 1], fill=BAR)
        d.text((cx - 14, BASE + 8), lab, fill="black", font=fs)
        if show:
            d.text((cx - 10, BASE - v * PX_PER_UNIT - 20), str(v), fill="black", font=fs)
    d.line([(BX0 - 10, BASE), (BX0 + BW_TOTAL, BASE)], fill="black", width=1)
    qt = {"easy": "max_label", "medium": "sum_two", "hard": "diff_two"}[diff]
    val = dict(zip(labels, values))
    if qt == "max_label":
        q, ans = "Which month has the highest value? Answer with the month name only.", max(val, key=val.get)
    elif qt == "sum_two":
        a, b = rng.sample(labels, 2)
        q, ans = f"What is the combined value of {a} and {b}? Answer with a number only.", str(val[a] + val[b])
    else:
        a, b = sorted(rng.sample(labels, 2), key=lambda x: -val[x])
        q, ans = f"How many units higher is {a} than {b}? Answer with a number only.", str(val[a] - val[b])
    return img, q, ans, dict(labels=labels, values=values, qtype=qt, show_values=show)


def verify_bar(img, params, question):
    """Re-derive bar values purely from pixels and recompute the answer."""
    px, n = img.load(), len(params["labels"])
    centres, _ = _bar_centres(n)
    vals = []
    for cx in centres:
        h, y = 0, BASE - 1
        while y > 0 and px[cx, y] == BAR:
            h += 1
            y -= 1
        vals.append(h / PX_PER_UNIT)
    val = dict(zip(params["labels"], vals))
    qt = params["qtype"]
    if qt == "max_label":
        return max(val, key=val.get)
    words = [w.strip("?.,") for w in question.split()]
    a, b = [w for w in words if w in val][:2]
    return str(int(val[a] + val[b])) if qt == "sum_two" else str(int(val[a] - val[b]))


# ------------------------------------------------------------------ shape counting
def _draw_shape(d, shape, x, y, col):
    if shape == "circle":
        d.ellipse([x, y, x + S - 1, y + S - 1], fill=col)
    elif shape == "square":
        d.rectangle([x, y, x + S - 1, y + S - 1], fill=col)
    else:
        d.polygon([(x + S // 2, y), (x, y + S - 1), (x + S - 1, y + S - 1)], fill=col)


def gen_shapes(rng, diff):
    n = {"easy": rng.randint(5, 8), "medium": rng.randint(9, 14), "hard": rng.randint(14, 20)}[diff]
    cols = list(COLORS)[:{"easy": 2, "medium": 3, "hard": 4}[diff]]
    shapes_pool = ["circle", "square", "triangle"]
    cells = rng.sample([(cx, cy) for cx in range(8) for cy in range(5)], n)
    items = [(rng.choice(cols), rng.choice(shapes_pool) if diff != "easy" else "circle", cx, cy) for cx, cy in cells]
    img = Image.new("RGB", (480, 300), "white")
    d = ImageDraw.Draw(img)
    for col, sh, cx, cy in items:
        _draw_shape(d, sh, cx * 60 + 12 + rng.randint(-6, 6), cy * 60 + 6 + rng.randint(-4, 4), COLORS[col])
    tcol, tsh, _, _ = rng.choice(items)
    if diff == "hard":
        q = f"How many {tcol} {tsh}s are in the image? Answer with a number only."
        ans = sum(1 for c, s, _, _ in items if c == tcol and s == tsh)
    else:
        q = f"How many {tcol} shapes are in the image? Answer with a number only."
        ans = sum(1 for c, _, _, _ in items if c == tcol)
    return img, q, str(ans), dict(target_color=tcol, target_shape=tsh if diff == "hard" else None, n_shapes=n)


def verify_shapes(img, params, question):
    w, h = img.size
    px = img.load()
    inv = {v: k for k, v in COLORS.items()}
    seen = set()
    count = 0
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            if c in inv and (x, y) not in seen:
                stack, comp = [(x, y)], []
                seen.add((x, y))
                while stack:
                    cx, cy = stack.pop()
                    comp.append((cx, cy))
                    for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                        if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in seen and px[nx, ny] == c:
                            seen.add((nx, ny))
                            stack.append((nx, ny))
                if inv[c] != params["target_color"]:
                    continue
                xs, ys = [p[0] for p in comp], [p[1] for p in comp]
                ratio = len(comp) / ((max(xs) - min(xs) + 1) * (max(ys) - min(ys) + 1))
                shape = "square" if ratio > .93 else "circle" if ratio > .65 else "triangle"
                if params["target_shape"] in (None, shape):
                    count += 1
    return str(count)


VISION_FAMILIES = {"bar_chart": (gen_bar, verify_bar), "shape_count": (gen_shapes, verify_shapes)}


def generate_vision(n, seed, seen=None, offset=0):
    seen = set() if seen is None else seen
    master = random.Random(f"v{seed}")
    combos = [(f, d) for f in VISION_FAMILIES for d in DIFFS]
    master.shuffle(combos)
    tasks = []
    for i in range(n):
        fam, diff = combos[i % len(combos)]
        for attempt in range(50):
            rng = random.Random(f"{seed}/v{i}/{attempt}")
            img, q, ans, params = VISION_FAMILIES[fam][0](rng, diff)
            fp = sha(fam + q + ans + repr(params) + img.tobytes().hex()[:20000])
            if fp not in seen:
                seen.add(fp)
                break
        tasks.append(dict(
            task_id=f"CTF-{fam[:4].upper()}-{fp[:8]}", type="multimodal", family=fam, difficulty=diff,
            requirement=q, entrypoint=None, kind="vision", reference_code=None, tests="pixel_verifier",
            synthetic_image="image.png", reference_answer=ans, validation_status="PENDING", params=params,
            fingerprint=fp, seed=seed, n_tests=1, _image=img))
    return tasks
