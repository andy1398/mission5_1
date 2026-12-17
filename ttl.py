"""EXPIRE, TTL과 시간 만료 판정."""

import time


class TTLManager:
    def __init__(self, redis):
        self.redis = redis

    def expire(self, key, seconds):
        """키가 있으면 seconds초 뒤에 삭제되도록 예약한다."""
        self.redis.purge_expired()
        entry = self.redis.data.get(key)
        if entry is None:
            return 0
        if seconds <= 0:
            self.redis.remove_key(key)
            return 1
        now = time.time()
        entry.expire_at = now + seconds
        entry.version += 1
        item = (entry.expire_at, key, entry.version)
        self.redis.expiration_heap.push(item)
        return 1

    def ttl(self, key):
        """키 없음 -2, 만료 설정 없음 -1, 그 외 남은 초."""
        self.redis.purge_expired()
        entry = self.redis.data.get(key)
        if entry is None:
            return -2
        if entry.expire_at is None:
            return -1
        now = time.time()
        remaining = entry.expire_at - now
        seconds = int(remaining)
        if seconds < 0:
            return 0
        return seconds

    def is_expired(self, key):
        entry = self.redis.data.get(key)
        if entry is None:
            return False
        if entry.expire_at is None:
            return False
        now = time.time()
        if entry.expire_at <= now:
            return True
        return False
