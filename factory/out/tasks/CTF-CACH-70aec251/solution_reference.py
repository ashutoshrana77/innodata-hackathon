class TTLCache:
    def __init__(self, capacity, ttl):
        self.capacity = capacity
        self.ttl = ttl
        self._d = {}  # key -> (value, stored_at); dict order = eviction order

    def _purge(self, now):
        for k in [k for k, (v, t) in self._d.items() if now - t >= self.ttl]:
            del self._d[k]

    def put(self, key, value, now):
        self._purge(now)
        if key in self._d:
            del self._d[key]
        elif len(self._d) >= self.capacity:
            del self._d[next(iter(self._d))]
        self._d[key] = (value, now)

    def get(self, key, now):
        self._purge(now)
        if key not in self._d:
            return None
        value, t = self._d[key]
        del self._d[key]
        self._d[key] = (value, t)
        return value

    def size(self, now):
        self._purge(now)
        return len(self._d)
