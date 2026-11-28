import re

_SPLIT = re.compile('[;:/\\ ]+')

def token_counts(text):
    counts = {}
    for p in _SPLIT.split(text):
        t = p.lower()
        if len(t) < 2:
            continue
        if t.isdigit():
            continue
        counts[t] = counts.get(t, 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
