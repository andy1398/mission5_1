"""Mini Redis 명령어를 처리하고 해시맵, 최근 사용 순서, 만료 시간을 관리한다."""

from __future__ import annotations

import time
from typing import Dict, List, Optional

from doubly_linked_list import DoublyLinkedList, Node
from errors import INTEGER_ERROR, unknown_command, wrong_number_of_arguments
from hashmap import HashMap
from min_heap import Expiration, MinHeap


def bulk_string(value: str) -> str:
    """파이썬 문자열을 redis-cli처럼 큰따옴표로 감싸 출력한다."""
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    escaped = escaped.replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t")
    return '"' + escaped + '"'


def integer(value: int) -> str:
    return "(integer) " + str(value)


# 키에 대응하는 값과 만료 및 LRU 관리 정보를 저장하는 클래스.
class Entry:
    """저장된 값과 선택적인 만료 시각, 최근 사용 목록의 노드 위치를 보관한다."""

    def __init__(self, value: str) -> None:
        self.value: str = value
        self.expire_at: Optional[float] = None
        self.lru_node: Optional[Node] = None
        self.version: int = 0


# 명령어를 처리하고 전체 Redis 기능을 관리하는 클래스.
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
        """키를 삭제하고 다시 만들었을 때 이전 만료 정보와 혼동하지 않도록 고유 번호를 만든다."""
        self._next_ttl_version += 1
        return self._next_ttl_version

    def execute(self, command: str, args: List[str]) -> str:
        """분리된 명령어를 해당 기능에 전달하고 redis-cli 형식의 결과를 반환한다."""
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
        """키를 삭제하면서 메모리 사용량과 최근 사용 목록도 함께 갱신한다."""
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
        """힙에 저장된 만료 정보 중 현재 키의 유효한 만료 시각과 일치하는 항목만 삭제한다."""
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
