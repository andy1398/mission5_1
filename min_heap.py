"""리스트로 만든 최소 힙. 가장 작은 만료 시각이 맨 앞에 온다."""

from typing import List, Optional, Tuple

Expiration = Tuple[float, str, int]


# 만료 시각이 가장 이른 키를 찾기 위한 최소 힙 클래스.
class MinHeap:
    def __init__(self) -> None:
        self.items: List[Expiration] = []

    def push(self, item: Expiration) -> None:
        self.items.append(item)
        index: int = len(self.items) - 1
        self._heapify_up(index)

    def pop(self) -> Optional[Expiration]:
        if len(self.items) == 0:
            return None
        smallest: Expiration = self.items[0]
        last: Expiration = self.items.pop()
        if len(self.items) > 0:
            self.items[0] = last
            self._heapify_down(0)
        return smallest

    def peek(self) -> Optional[Expiration]:
        if len(self.items) == 0:
            return None
        return self.items[0]

    def size(self) -> int:
        return len(self.items)

    def _heapify_up(self, index: int) -> None:
        """부모가 더 크면 교환하며 올라간다."""
        while index > 0:
            parent: int = (index - 1) // 2
            if self.items[parent] <= self.items[index]:
                break
            temp: Expiration = self.items[parent]
            self.items[parent] = self.items[index]
            self.items[index] = temp
            index = parent

    def _heapify_down(self, index: int) -> None:
        """작은 자식과 교환하며 내려간다."""
        count: int = len(self.items)
        while True:
            left: int = index * 2 + 1
            right: int = index * 2 + 2
            smallest: int = index
            if left < count:
                if self.items[left] < self.items[smallest]:
                    smallest = left
            if right < count:
                if self.items[right] < self.items[smallest]:
                    smallest = right
            if smallest == index:
                break
            temp: Expiration = self.items[index]
            self.items[index] = self.items[smallest]
            self.items[smallest] = temp
            index = smallest
