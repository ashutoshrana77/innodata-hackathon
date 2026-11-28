Implement `rolling_max(values: list[int]) -> list[int]`.

Slide a window of exactly **4** elements over `values`, starting at index 0 and advancing by **1** each time. Only full windows count (a window may not run past the end). For each window return the maximum of its elements. Negative numbers must be treated as 0 before aggregating (do not modify the input list). Return the results in order; return `[]` when no full window fits.

**Example:** `rolling_max([4, -7, 6, 12])` returns `[12]`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.