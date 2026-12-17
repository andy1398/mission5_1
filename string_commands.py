"""문자열 키를 저장·조회·삭제하는 명령어."""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional
from mini_redis import Entry
from memory import MemoryManager
from errors import OOM_ERROR

if TYPE_CHECKING:
    from mini_redis import MiniRedis


class StringCommands:
    def __init__(self, redis: MiniRedis) -> None:
        self.redis: MiniRedis = redis

    def set(self, key: str, value: str) -> str:
        """값을 저장하고 TTL을 초기화하며 LRU를 갱신한다."""
        redis: MiniRedis = self.redis
        memory: MemoryManager = MemoryManager(redis)
        new_size: int = memory.entry_size(key, value)
        if redis.maxmemory > 0 and new_size > redis.maxmemory:
            return OOM_ERROR

        old: Optional[Entry] = redis.data.get(key)
        if old is None:
            entry: Entry = Entry(value)
            redis.data.put(key, entry)
            redis.used_memory += new_size
        else:
            old_size: int = memory.entry_size(key, old.value)
            redis.used_memory = redis.used_memory - old_size
            old.value = value
            old.expire_at = None
            old.version += 1
            redis.used_memory += new_size
        redis.touch_key(key)
        memory.evict_if_needed()
        return "OK"

    def get(self, key: str) -> str:
        """키가 없으면 (nil), 있으면 값을 반환한다."""
        self.redis.purge_expired()
        entry: Optional[Entry] = self.redis.data.get(key)
        if entry is None:
            return "(nil)"
        self.redis.touch_key(key)
        return entry.value

    def delete(self, key: str) -> int:
        self.redis.purge_expired()
        removed: bool = self.redis.remove_key(key)
        if removed:
            return 1
        return 0

    def exists(self, key: str) -> int:
        self.redis.purge_expired()
        found: bool = self.redis.data.contains(key)
        if found:
            return 1
        return 0

    def dbsize(self) -> int:
        self.redis.purge_expired()
        return self.redis.data.size()

    def keys(self) -> List[str]:
        self.redis.purge_expired()
        return self.redis.data.keys()
