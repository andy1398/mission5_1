"""EXPIRE, TTL과 시간 만료 판정."""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional
import time
from min_heap import Expiration

if TYPE_CHECKING:
    from mini_redis import MiniRedis


class TTLManager:
    def __init__(self, redis: MiniRedis) -> None:
        self.redis: MiniRedis = redis

    def expire(self, key: str, seconds: int) -> int:
        """키가 있으면 seconds초 뒤에 삭제되도록 예약한다."""
        self.redis.purge_expired()
        entry: Optional[Entry] = self.redis.data.get(key)
        if entry is None:
            return 0
        if seconds <= 0:
            self.redis.remove_key(key)
            return 1
        now: float = time.time()
        entry.expire_at = now + seconds
        entry.version += 1
        item: Expiration = (entry.expire_at, key, entry.version)
        self.redis.expiration_heap.push(item)
        return 1

    def ttl(self, key: str) -> int:
        """키 없음 -2, 만료 설정 없음 -1, 그 외 남은 초."""
        self.redis.purge_expired()
        entry: Optional[Entry] = self.redis.data.get(key)
        if entry is None:
            return -2
        if entry.expire_at is None:
            return -1
        now: float = time.time()
        remaining: float = entry.expire_at - now
        seconds: int = int(remaining)
        if seconds < 0:
            return 0
        return seconds

    def is_expired(self, key: str) -> bool:
        entry: Optional[Entry] = self.redis.data.get(key)
        if entry is None:
            return False
        if entry.expire_at is None:
            return False
        now: float = time.time()
        if entry.expire_at <= now:
            return True
        return False
