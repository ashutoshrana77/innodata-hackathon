Implement `rle_encode(s: str) -> str`. Inputs contain only ASCII letters. Replace every maximal run of the same character whose length is **at least 5** with the run length (decimal) before the character (e.g. a run of 5 `x` becomes `5x`). Runs shorter than 5 are copied unchanged. Also implement `rle_decode(s: str) -> str`, the exact inverse (`rle_decode(rle_encode(x)) == x`).

**Example:** `rle_encode('yyybyyyyy')` returns `'yyyb5y'`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.