"""해시맵, LRU 리스트, TTL 힙을 하나로 관리하는 Mini Redis."""

import time
from hashmap import HashMap
from doubly_linked_list import DoublyLinkedList
from min_heap import MinHeap
from errors import INTEGER_ERROR, unknown_command, wrong_number_of_arguments


class Entry:
    """값과 TTL, LRU 노드, TTL 버전 정보를 가진다."""

    def __init__(self, value):
        self.value = value
        self.expire_at = None
        self.lru_node = None
        self.version = 0


class MiniRedis:
    def __init__(self):
        self.data = HashMap()
        self.lru = DoublyLinkedList()
        self.expiration_heap = MinHeap()
        self.used_memory = 0
        self.maxmemory = 0
        self.evicted_keys = 0

    def execute(self, command, args):
        """입력 명령어를 해당 기능으로 연결한다."""
        from string_commands import StringCommands
        from memory import MemoryManager
        from ttl import TTLManager

        self.purge_expired()
        strings = StringCommands(self)
        memory = MemoryManager(self)
        ttl = TTLManager(self)
        command = command.upper()

        counts = {
            "SET": 2, "GET": 1, "DEL": 1, "EXISTS": 1,
            "DBSIZE": 0, "KEYS": 0, "EXPIRE": 2, "TTL": 1
        }
        if command in counts and len(args) != counts[command]:
            return wrong_number_of_arguments(command)

        if command == "SET":
            return strings.set(args[0], args[1])
        if command == "GET":
            return strings.get(args[0])
        if command == "DEL":
            result = strings.delete(args[0])
            return str(result)
        if command == "EXISTS":
            result = strings.exists(args[0])
            return str(result)
        if command == "DBSIZE":
            result = strings.dbsize()
            return str(result)
        if command == "KEYS":
            keys = strings.keys()
            if len(keys) == 0:
                return "(empty list)"
            return "\n".join(keys)
        if command == "EXPIRE":
            try:
                key = args[0]
                seconds = int(args[1])
                result = ttl.expire(key, seconds)
                return str(result)
            except ValueError:
                return INTEGER_ERROR
        if command == "TTL":
            result = ttl.ttl(args[0])
            return str(result)
        if command == "CONFIG":
            if len(args) != 3 or args[0].upper() != "SET" or args[1].upper() != "MAXMEMORY":
                return wrong_number_of_arguments(command)
            try:
                limit = int(args[2])
                return memory.config_set_maxmemory(limit)
            except ValueError:
                return INTEGER_ERROR
        if command == "INFO":
            if len(args) != 1 or args[0].upper() != "MEMORY":
                return wrong_number_of_arguments(command)
            return memory.info_memory()
        return unknown_command(command)

    def remove_key(self, key):
        """삭제할 때 메모리와 LRU도 함께 수정한다."""
        entry = self.data.remove(key)
        if entry is None:
            return False
        from memory import MemoryManager
        memory = MemoryManager(self)
        size = memory.entry_size(key, entry.value)
        self.used_memory = self.used_memory - size
        self.lru.remove_node(entry.lru_node)
        return True

    def touch_key(self, key):
        """접근한 키를 가장 최근 사용 위치로 옮긴다."""
        entry = self.data.get(key)
        if entry is None:
            return
        if entry.lru_node is None:
            entry.lru_node = self.lru.insert_front(key)
        else:
            self.lru.move_to_front(entry.lru_node)

    def purge_expired(self):
        """힙 맨 앞부터 이미 만료된 키를 삭제한다."""
        now = time.time()
        while self.expiration_heap.peek() is not None:
            item = self.expiration_heap.peek()
            expire_at = item[0]
            key = item[1]
            version = item[2]
            if expire_at > now:
                break
            self.expiration_heap.pop()
            entry = self.data.get(key)
            if entry is None:
                continue
            if entry.version != version:
                continue
            if entry.expire_at != expire_at:
                continue
            self.remove_key(key)
