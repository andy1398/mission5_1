"""Mini Redis command routing and shared hash map/LRU/TTL state."""

from __future__ import annotations

import time
from typing import Dict, List, Optional

from doubly_linked_list import DoublyLinkedList, Node
from errors import INTEGER_ERROR, unknown_command, wrong_number_of_arguments
from hashmap import HashMap
from min_heap import Expiration, MinHeap


def bulk_string(value: str) -> str:
    """Render a Python string as the quoted output of redis-cli."""
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    escaped = escaped.replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t")
    return '"' + escaped + '"'


def integer(value: int) -> str:
    return "(integer) " + str(value)


class Entry:
    """Stored value, optional deadline and position in the LRU list."""

    def __init__(self, value: str) -> None:
        self.value: str = value
        self.expire_at: Optional[float] = None
        self.lru_node: Optional[Node] = None
        self.version: int = 0


class MiniRedis:
    def __init__(self) -> None:
        self.data: HashMap[Entry] = HashMap()
        self.lru: DoublyLinkedList = DoublyLinkedList()
        self.expiration_heap: MinHeap = MinHeap()
        self.used_memory: int = 0
        self.maxmemory: int = 0
        self.evicted_keys: int = 0
        self._next_ttl_version: int = 0

    def next_ttl_version(self) -> int:
        """Unique token prevents stale heap items matching a recreated key."""
        self._next_ttl_version += 1
        return self._next_ttl_version

    def execute(self, command: str, args: List[str]) -> str:
        """Dispatch a parsed command and return redis-cli-style output."""
        from memory import MemoryManager
        from string_commands import StringCommands
        from ttl import TTLManager

        self.purge_expired()
        strings: StringCommands = StringCommands(self)
        memory: MemoryManager = MemoryManager(self)
        ttl: TTLManager = TTLManager(self)
        command = command.upper()

        counts: Dict[str, int] = {
            "SET": 2, "GET": 1, "DEL": 1, "EXISTS": 1,
            "DBSIZE": 0, "KEYS": 0, "EXPIRE": 2, "TTL": 1,
        }
        if command in counts and len(args) != counts[command]:
            return wrong_number_of_arguments(command)

        if command == "SET":
            return strings.set(args[0], args[1])
        if command == "GET":
            value: Optional[str] = strings.get(args[0])
            return "(nil)" if value is None else bulk_string(value)
        if command == "DEL":
            return integer(strings.delete(args[0]))
        if command == "EXISTS":
            return integer(strings.exists(args[0]))
        if command == "DBSIZE":
            return integer(strings.dbsize())
        if command == "KEYS":
            keys: List[str] = sorted(strings.keys())
            if not keys:
                return "(empty array)"
            return "\n".join(str(i) + ") " + bulk_string(key) for i, key in enumerate(keys, 1))
        if command == "EXPIRE":
            try:
                seconds: int = int(args[1])
            except ValueError:
                return INTEGER_ERROR
            return integer(ttl.expire(args[0], seconds))
        if command == "TTL":
            return integer(ttl.ttl(args[0]))
        if command == "CONFIG":
            if len(args) != 3 or args[0].upper() != "SET" or args[1].upper() != "MAXMEMORY":
                return wrong_number_of_arguments(command)
            try:
                limit: int = int(args[2])
            except ValueError:
                return INTEGER_ERROR
            return memory.config_set_maxmemory(limit)
        if command == "INFO":
            if len(args) != 1 or args[0].upper() != "MEMORY":
                return wrong_number_of_arguments(command)
            return memory.info_memory()
        return unknown_command(command)

    def remove_key(self, key: str) -> bool:
        """Remove key and keep memory usage and LRU list consistent."""
        entry: Optional[Entry] = self.data.remove(key)
        if entry is None:
            return False
        from memory import MemoryManager
        memory: MemoryManager = MemoryManager(self)
        self.used_memory -= memory.entry_size(key, entry.value)
        self.lru.remove_node(entry.lru_node)
        return True

    def touch_key(self, key: str) -> None:
        entry: Optional[Entry] = self.data.get(key)
        if entry is None:
            return
        if entry.lru_node is None:
            entry.lru_node = self.lru.insert_front(key)
        else:
            self.lru.move_to_front(entry.lru_node)

    def purge_expired(self) -> None:
        """Delete only heap items that still refer to the active deadline."""
        now: float = time.time()
        while True:
            item: Optional[Expiration] = self.expiration_heap.peek()
            if item is None or item[0] > now:
                break
            self.expiration_heap.pop()
            expire_at, key, version = item
            entry: Optional[Entry] = self.data.get(key)
            if entry is None or entry.version != version or entry.expire_at != expire_at:
                continue
            self.remove_key(key)
