Implement `rolling_range(values: list[int]) -> list[int]`.

Slide a window of exactly **3** elements over `values`, starting at index 0 and advancing by **1** each time. Only full windows count (a window may not run past the end). For each window return the difference between the maximum and the minimum of its elements. Return the results in order; return `[]` when no full window fits.

**Example:** `rolling_range([-9, -1, 1])` returns `[10]`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.