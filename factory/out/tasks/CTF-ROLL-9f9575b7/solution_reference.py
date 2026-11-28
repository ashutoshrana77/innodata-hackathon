def rolling_min(values):
    v = [x if x >= 0 else 0 for x in values]
    out = []
    for i in range(0, len(v) - 4 + 1, 2):
        w = v[i:i + 4]
        out.append(min(w))
    return out
