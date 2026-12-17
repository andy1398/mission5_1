"""문자열 키를 저장·조회·삭제하는 명령어."""

from mini_redis import Entry
from memory import MemoryManager
from errors import OOM_ERROR


class StringCommands:
    def __init__(self, redis):
        self.redis = redis

    def set(self, key, value):
        """값을 저장하고 TTL을 초기화하며 LRU를 갱신한다."""
        redis = self.redis
        memory = MemoryManager(redis)
        new_size = memory.entry_size(key, value)
        if redis.maxmemory > 0 and new_size > redis.maxmemory:
            return OOM_ERROR

        old = redis.data.get(key)
        if old is None:
            entry = Entry(value)
            redis.data.put(key, entry)
            redis.used_memory += new_size
        else:
            old_size = memory.entry_size(key, old.value)
            redis.used_memory = redis.used_memory - old_size
            old.value = value
            old.expire_at = None
            old.version += 1
            redis.used_memory += new_size
        redis.touch_key(key)
        memory.evict_if_needed()
        return "OK"

    def get(self, key):
        """키가 없으면 (nil), 있으면 값을 반환한다."""
        self.redis.purge_expired()
        entry = self.redis.data.get(key)
        if entry is None:
            return "(nil)"
        self.redis.touch_key(key)
        return entry.value

    def delete(self, key):
        self.redis.purge_expired()
        removed = self.redis.remove_key(key)
        if removed:
            return 1
        return 0

    def exists(self, key):
        self.redis.purge_expired()
        found = self.redis.data.contains(key)
        if found:
            return 1
        return 0

    def dbsize(self):
        self.redis.purge_expired()
        return self.redis.data.size()

    def keys(self):
        self.redis.purge_expired()
        return self.redis.data.keys()
