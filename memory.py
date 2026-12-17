"""메모리 제한과 LRU 방식의 오래된 키 제거."""

class MemoryManager:
    def __init__(self, redis):
        self.redis = redis

    def entry_size(self, key, value):
        """키와 값의 UTF-8 바이트 수 합계."""
        key_bytes = key.encode("utf-8")
        value_bytes = value.encode("utf-8")
        key_size = len(key_bytes)
        value_size = len(value_bytes)
        total_size = key_size + value_size
        return total_size

    def config_set_maxmemory(self, bytes_limit):
        """0은 무제한, 양수는 최대 바이트 수."""
        if bytes_limit < 0:
            from errors import INTEGER_ERROR
            return INTEGER_ERROR
        self.redis.maxmemory = bytes_limit
        self.redis.purge_expired()
        self.evict_if_needed()
        return "OK"

    def info_memory(self):
        """메모리 사용량과 제거된 키 수를 출력한다."""
        self.redis.purge_expired()
        used = str(self.redis.used_memory)
        maximum = str(self.redis.maxmemory)
        evicted = str(self.redis.evicted_keys)
        result = "used_memory:" + used
        result = result + "\nmaxmemory:" + maximum
        result = result + "\nevicted_keys:" + evicted
        return result

    def evict_if_needed(self):
        """제한을 넘으면 LRU 뒤쪽 키를 제거한다."""
        redis = self.redis
        if redis.maxmemory == 0:
            return
        while redis.used_memory > redis.maxmemory:
            if redis.lru.tail is None:
                break
            key = redis.lru.tail.data
            redis.remove_key(key)
            redis.evicted_keys += 1
