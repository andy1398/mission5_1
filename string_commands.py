"""String commands: SET, GET, DEL, EXISTS, DBSIZE, KEYS."""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional

from errors import OOM_ERROR
from memory import MemoryManager
from mini_redis import Entry

if TYPE_CHECKING:
    from mini_redis import MiniRedis


class StringCommands:
    def __init__(self, redis: MiniRedis) -> None:
        self.redis: MiniRedis = redis

    def set(self, key: str, value: str) -> str:
        """Write a value, clear its TTL and mark it most recently used."""
        redis: MiniRedis = self.redis
        memory: MemoryManager = MemoryManager(redis)
        new_size: int = memory.entry_size(key, value)
        if redis.maxmemory > 0 and new_size > redis.maxmemory:
            return OOM_ERROR

        old: Optional[Entry] = redis.data.get(key)
        if old is None:
            redis.data.put(key, Entry(value))
            redis.used_memory += new_size
        else:
            redis.used_memory -= memory.entry_size(key, old.value)
            old.value = value
            old.expire_at = None
            old.version = redis.next_ttl_version()
            redis.used_memory += new_size

        redis.touch_key(key)
        memory.evict_if_needed()
        return "OK"

    def get(self, key: str) -> Optional[str]:
        self.redis.purge_expired()
        entry: Optional[Entry] = self.redis.data.get(key)
        if entry is None:
            return None
        self.redis.touch_key(key)
        return entry.value

    def delete(self, key: str) -> int:
        self.redis.purge_expired()
        return int(self.redis.remove_key(key))

    def exists(self, key: str) -> int:
        self.redis.purge_expired()
        return int(self.redis.data.contains(key))

    def dbsize(self) -> int:
        self.redis.purge_expired()
        return self.redis.data.size()

    def keys(self) -> List[str]:
        self.redis.purge_expired()
        return self.redis.data.keys()
