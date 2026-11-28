Implement `rolling_min(values: list[int]) -> list[int]`.

Slide a window of exactly **4** elements over `values`, starting at index 0 and advancing by **2** each time. Only full windows count (a window may not run past the end). For each window return the minimum of its elements. Negative numbers must be treated as 0 before aggregating (do not modify the input list). Return the results in order; return `[]` when no full window fits.

**Example:** `rolling_min([15, -5, 9, 2])` returns `[0]`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.