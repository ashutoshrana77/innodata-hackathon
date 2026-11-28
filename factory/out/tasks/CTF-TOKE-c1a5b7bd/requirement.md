Implement `token_counts(text: str) -> list[tuple[str, int]]`.

Split `text` on runs of any of these delimiter characters: ';' ':' '/' ' '. Lower-case each token and discard tokens shorter than **2** characters. Also discard tokens made only of digits. Return `(token, count)` pairs sorted by count descending, then token ascending.

**Example:** `token_counts(' lu daprilu::lu;;priten::lusa:')` returns `[('lu', 2), ('daprilu', 1), ('lusa', 1), ('priten', 1)]`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.