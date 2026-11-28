def rolling_range(values):
    v = list(values)
    out = []
    for i in range(0, len(v) - 3 + 1, 1):
        w = v[i:i + 3]
        out.append(max(w) - min(w))
    return out
