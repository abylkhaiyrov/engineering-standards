import functools
import threading
import time


class TTLCache:
    def __init__(self, ttl_seconds, clock=time.monotonic):
        self._ttl = ttl_seconds
        self._clock = clock
        self._entries = {}
        self._lock = threading.Lock()

    def get_or_compute(self, key, compute):
        now = self._clock()
        with self._lock:
            entry = self._entries.get(key)
            if entry is not None and entry[0] > now:
                return entry[1]
        value = compute()
        with self._lock:
            self._entries = {k: v for k, v in self._entries.items() if v[0] > now}
            self._entries[key] = (now + self._ttl, value)
        return value


def cached(cache, name, method):
    @functools.wraps(method)
    def wrapper(ctx, *args):
        key = (name, *args)
        return cache.get_or_compute(key, lambda: method(ctx, *args))

    return wrapper
