def rolling_sum(values):
    v = [x if x >= 0 else 0 for x in values]
    out = []
    for i in range(0, len(v) - 5 + 1, 1):
        w = v[i:i + 5]
        out.append(sum(w))
    return out
