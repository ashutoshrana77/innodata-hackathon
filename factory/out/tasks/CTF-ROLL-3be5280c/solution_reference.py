def rolling_sum(values):
    v = [x if x >= 0 else 0 for x in values]
    out = []
    for i in range(0, len(v) - 6 + 1, 3):
        w = v[i:i + 6]
        out.append(sum(w))
    return out
