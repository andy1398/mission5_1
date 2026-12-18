"""직접 구현한 최소 힙을 사용하여 EXPIRE와 TTL 명령어를 처리한다."""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, Optional

from min_heap import Expiration

if TYPE_CHECKING:
    from mini_redis import Entry, MiniRedis


# 키의 만료 시간을 설정하고 조회하는 클래스.
class TTLManager:
    def __init__(self, redis: MiniRedis) -> None:
        self.redis: MiniRedis = redis

    def expire(self, key: str, seconds: int) -> int:
        """만료 시각을 설정하고, 지정한 시간이 0 이하이면 키를 즉시 삭제한다."""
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
        """키가 없으면 -2, 만료 시간이 없으면 -1, 그 외에는 남은 시간을 초 단위 정수로 반환한다."""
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
