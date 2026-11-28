def rolling_max(values):
    v = [x if x >= 0 else 0 for x in values]
    out = []
    for i in range(0, len(v) - 4 + 1, 1):
        w = v[i:i + 4]
        out.append(max(w))
    return out
