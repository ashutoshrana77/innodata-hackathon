Implement `coalesce_ranges(intervals: list[tuple[int, int]]) -> list[tuple]`.

Each interval is a closed integer range `(start, end)` with `start <= end`. The input is unsorted and may contain duplicates/overlaps. Process intervals in order of start and merge an interval into the current merged range when `start - merged_end <= 7`. The merged end is the maximum end seen. Return a list of tuples `(start, end, count)` sorted by start, where `count` is the number of original intervals absorbed.

**Example:** `coalesce_ranges([(11, 17)])` returns `[(11, 17, 1)]`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.