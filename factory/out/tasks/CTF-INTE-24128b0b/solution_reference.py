def coalesce_ranges(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s - out[-1][1] <= 7:
            out[-1][1] = max(out[-1][1], e)
            out[-1][2] += 1
        else:
            out.append([s, e, 1])
    return [tuple(x) for x in out]
