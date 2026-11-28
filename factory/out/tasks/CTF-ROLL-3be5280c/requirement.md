Implement `rolling_sum(values: list[int]) -> list[int]`.

Slide a window of exactly **6** elements over `values`, starting at index 0 and advancing by **3** each time. Only full windows count (a window may not run past the end). For each window return the sum of its elements. Negative numbers must be treated as 0 before aggregating (do not modify the input list). Return the results in order; return `[]` when no full window fits.

**Example:** `rolling_sum([-4, -7, 12, 2, 7, 11])` returns `[32]`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.