"""체이닝 방식 해시맵. 충돌한 항목은 연결 리스트로 저장한다."""

from __future__ import annotations

from typing import Generic, List, Optional, TypeVar

V = TypeVar("V")


# 해시맵의 키와 값 및 충돌 연결 정보를 저장하는 클래스.
class HashEntry(Generic[V]):
    def __init__(self, key: str, value: V, next_entry: Optional[HashEntry[V]] = None) -> None:
        self.key: str = key
        self.value: V = value
        self.next: Optional[HashEntry[V]] = next_entry


# 키와 값을 효율적으로 저장하고 조회하는 해시맵 클래스.
class HashMap(Generic[V]):
    def __init__(self, initial_capacity: int = 8) -> None:
        self.capacity: int = initial_capacity
        self.buckets: List[Optional[HashEntry[V]]] = [None] * initial_capacity
        self._size: int = 0

    def _hash(self, key: str) -> int:
        """문자열의 글자 코드를 더해 버킷 위치를 계산한다."""
        total: int = 0
        for char in key:
            number: int = ord(char)
            total = total + number
        index: int = total % self.capacity
        return index

    def _resize(self) -> None:
        """버킷 크기를 두 배로 늘리고 기존 데이터를 다시 넣는다."""
        old_buckets: List[Optional[HashEntry[V]]] = self.buckets
        self.capacity *= 2
        self.buckets = [None] * self.capacity
        self._size = 0
        for bucket in old_buckets:
            current: Optional[HashEntry[V]] = bucket
            while current is not None:
                self.put(current.key, current.value)
                current = current.next

    def put(self, key: str, value: V) -> None:
        """기존 키는 덮어쓰고, 새 키는 해당 버킷 앞에 추가한다."""
        index: int = self._hash(key)
        current: Optional[HashEntry[V]] = self.buckets[index]
        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next
        old_head: Optional[HashEntry[V]] = self.buckets[index]
        new_entry: HashEntry[V] = HashEntry(key, value, old_head)
        self.buckets[index] = new_entry
        self._size += 1
        load_factor: float = self._size / self.capacity
        if load_factor > 0.75:
            self._resize()

    def get(self, key: str) -> Optional[V]:
        """연결 리스트를 따라가며 키를 찾는다."""
        index: int = self._hash(key)
        current: Optional[HashEntry[V]] = self.buckets[index]
        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def remove(self, key: str) -> Optional[V]:
        """버킷에서 해당 키를 제거한다."""
        index: int = self._hash(key)
        current: Optional[HashEntry[V]] = self.buckets[index]
        previous: Optional[HashEntry[V]] = None
        while current is not None:
            if current.key == key:
                if previous is None:
                    self.buckets[index] = current.next
                else:
                    previous.next = current.next
                self._size -= 1
                return current.value
            previous = current
            current = current.next
        return None

    def contains(self, key: str) -> bool:
        value: V = self.get(key)
        if value is None:
            return False
        return True

    def keys(self) -> List[str]:
        result: List[str] = []
        for bucket in self.buckets:
            current: Optional[HashEntry[V]] = bucket
            while current is not None:
                result.append(current.key)
                current = current.next
        return result

    def size(self) -> int:
        return self._size
