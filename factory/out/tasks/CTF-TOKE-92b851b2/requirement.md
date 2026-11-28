Implement `token_counts(text: str) -> list[tuple[str, int]]`.

Split `text` on runs of any of these delimiter characters: '/' '-' ';'. Lower-case each token and discard tokens shorter than **3** characters. Return `(token, count)` pairs sorted by count descending, then token ascending.

**Example:** `token_counts('-PRI;;mi;;;X--')` returns `[('pri', 1)]`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.