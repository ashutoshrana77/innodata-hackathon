def count_islands(grid):
    h = len(grid)
    w = len(grid[0]) if h else 0
    seen, sizes = set(), []
    nbrs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for r in range(h):
        for c in range(w):
            if grid[r][c] == 'X' and (r, c) not in seen:
                stack, n = [(r, c)], 0
                seen.add((r, c))
                while stack:
                    y, x = stack.pop()
                    n += 1
                    for dy, dx in nbrs:
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < h and 0 <= nx < w and grid[ny][nx] == 'X' and (ny, nx) not in seen:
                            seen.add((ny, nx))
                            stack.append((ny, nx))
                if n >= 1:
                    sizes.append(n)
    return len(sizes)
