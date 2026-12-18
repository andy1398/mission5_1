"""고정 길이 ctypes 배열을 이용해 동적 배열의 확장을 직접 구현한다."""

from __future__ import annotations

import ctypes
from typing import Generic, Iterator, TypeVar, cast

T = TypeVar("T")


# 저장 공간을 자동으로 확장하며 원소를 관리하는 동적 배열 클래스.
class DynamicArray(Generic[T]):
    def __init__(self, capacity: int = 4) -> None:
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._size = 0
        self._data = self._allocate(capacity)

    @staticmethod
    def _allocate(capacity: int) -> ctypes.Array:
        return (ctypes.py_object * capacity)()

    @property
    def capacity(self) -> int:
        return self._capacity

    def __len__(self) -> int:
        return self._size

    def _index(self, index: int) -> int:
        if index < 0:
            index += self._size
        if not 0 <= index < self._size:
            raise IndexError("array index out of range")
        return index

    def __getitem__(self, index: int) -> T:
        return cast(T, self._data[self._index(index)])

    def __setitem__(self, index: int, value: T) -> None:
        self._data[self._index(index)] = value

    def __iter__(self) -> Iterator[T]:
        for index in range(self._size):
            yield self[index]

    def _grow(self) -> None:
        # 두 배 크기의 배열을 만들고 기존 원소를 하나씩 복사한다.
        new_capacity = self._capacity * 2
        new_data = self._allocate(new_capacity)
        for index in range(self._size):
            new_data[index] = self._data[index]
        self._data = new_data
        self._capacity = new_capacity

    def append(self, value: T) -> None:
        if self._size == self._capacity:
            self._grow()
        self._data[self._size] = value
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        if not 0 <= index <= self._size:
            raise IndexError("array index out of range")
        if self._size == self._capacity:
            self._grow()
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def pop(self, index: int = -1) -> T:
        index = self._index(index)
        value = self[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._size -= 1
        self._data[self._size] = None
        return value
