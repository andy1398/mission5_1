"""EXPIRE and TTL backed by the custom min heap."""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, Optional

from min_heap import Expiration

if TYPE_CHECKING:
    from mini_redis import Entry, MiniRedis


class TTLManager:
    def __init__(self, redis: MiniRedis) -> None:
        self.redis: MiniRedis = redis

    def expire(self, key: str, seconds: int) -> int:
        """Set a deadline, or delete immediately when seconds <= 0."""
        self.redis.purge_expired()
        entry: Optional[Entry] = self.redis.data.get(key)
        if entry is None:
            return 0
        if seconds <= 0:
            self.redis.remove_key(key)
            return 1
        deadline: float = time.time() + seconds
        entry.expire_at = deadline
        entry.version = self.redis.next_ttl_version()
        item: Expiration = (deadline, key, entry.version)
        self.redis.expiration_heap.push(item)
        return 1

    def ttl(self, key: str) -> int:
        """Return -2 if missing, -1 if persistent, else whole seconds left."""
        self.redis.purge_expired()
        entry: Optional[Entry] = self.redis.data.get(key)
        if entry is None:
            return -2
        if entry.expire_at is None:
            return -1
        remaining: float = entry.expire_at - time.time()
        if remaining <= 0:
            self.redis.remove_key(key)
            return -2
        return int(remaining)

    def is_expired(self, key: str) -> bool:
        entry: Optional[Entry] = self.redis.data.get(key)
        return entry is not None and entry.expire_at is not None and entry.expire_at <= time.time()
