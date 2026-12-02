"""Redis client used for caching, with an in-memory fallback.

Locally the app uses Redis on localhost (or REDIS_URL). In the hosted demo
there is no Redis server, so a small in-process stand-in with the same
methods (get, setex, delete, scan_iter, flushall) is used instead.
"""
import fnmatch
import os
import time

import redis


class MemoryCache:
    def __init__(self):
        self._data = {}

    def _alive(self, key):
        item = self._data.get(key)
        if item and item[1] is not None and item[1] < time.time():
            self._data.pop(key, None)
            return None
        return item

    def get(self, key):
        item = self._alive(key)
        return item[0] if item else None

    def set(self, key, value):
        self._data[key] = (value, None)
        return True

    def setex(self, key, seconds, value):
        self._data[key] = (value, time.time() + int(seconds))
        return True

    def delete(self, *keys):
        return sum(1 for k in keys if self._data.pop(k, None) is not None)

    def scan_iter(self, match="*"):
        return [k for k in list(self._data) if self._alive(k) and fnmatch.fnmatch(k, match)]

    def flushall(self):
        self._data.clear()
        return True


def _make_client():
    if os.getenv("HMS_DEMO") or os.getenv("VERCEL"):
        return MemoryCache()
    client = redis.Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"), decode_responses=True)
    try:
        client.ping()
        return client
    except redis.exceptions.ConnectionError:
        print("Redis not reachable; using in-memory cache.")
        return MemoryCache()


redis_client = _make_client()
