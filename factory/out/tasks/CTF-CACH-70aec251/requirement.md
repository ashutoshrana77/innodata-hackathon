Implement a class `TTLCache(capacity: int, ttl: int)` with methods `put(key, value, now)`, `get(key, now)` and `size(now)`. `now` is an integer timestamp supplied by the caller and never decreases. Rules:

1. An entry stored at time `t` is expired as soon as `now - t >= ttl` (it disappears exactly at `t + ttl`). Every method first drops expired entries.
2. `put` on an existing key replaces the value, resets its timestamp and makes it the newest entry.
3. `put` of a new key when the cache already holds `capacity` live entries first evicts the least recently used entry, where both `put` and a successful `get` count as a use.
4. `get` returns the value or `None`; it never extends the TTL.
5. `size` returns the number of live entries.

This task uses `capacity=3`, `ttl=6`.

**Example:** with `capacity=3, ttl=6`: `put('a', 1, 0)` then `get('a', 5)` returns `1`, but `get('a', 6)` returns `None`.

Return the complete contents of `solution.py` in a single ```python block. Use only the Python standard library. Do not read files or use the network.