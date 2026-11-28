Implement `rolling_sum(values: list[int]) -> list[int]`.

Slide a window of exactly **5** elements over `values`, starting at index 0 and advancing by **1** each time. Only full windows count (a window may not run past the end). For each window return the sum of its elements. Negative numbers must be treated as 0 before aggregating (do not modify the input list). Return the results in order; return `[]` when no full window fits.

**Example:** `rolling_sum([10, 14, 0, 5, 19])` returns `[48]`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.