"""최근 사용한 키는 앞(head), 오래된 키는 뒤(tail)에 둔다."""

from __future__ import annotations

from typing import List, Optional


# 이중 연결 리스트에서 키와 이전 및 다음 노드를 저장하는 클래스.
class Node:
    def __init__(self, data: str) -> None:
        self.prev: Optional[Node] = None
        self.next: Optional[Node] = None
        self.data: str = data


# 키의 최근 사용 순서를 관리하여 LRU를 구현하는 클래스.
class DoublyLinkedList:
    def __init__(self) -> None:
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None
        self._size: int = 0

    def insert_front(self, data: str) -> Node:
        """앞에 새 노드를 추가한다."""
        node: Node = Node(data)
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node
        self._size += 1
        return node

    def insert_back(self, data: str) -> Node:
        """뒤에 새 노드를 추가한다."""
        node: Node = Node(data)
        node.prev = self.tail
        if self.tail is not None:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node
        self._size += 1
        return node

    def remove_front(self) -> Optional[Node]:
        if self.head is None:
            return None
        node: Node = self.head
        self.remove_node(node)
        return node

    def remove_back(self) -> Optional[Node]:
        if self.tail is None:
            return None
        node: Node = self.tail
        self.remove_node(node)
        return node

    def remove_node(self, node: Optional[Node]) -> None:
        """앞뒤 노드를 직접 연결해 node를 제거한다."""
        if node is None:
            return
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = None
        node.next = None
        self._size -= 1

    def move_to_front(self, node: Optional[Node]) -> None:
        """기존 노드를 제거하지 않고 맨 앞으로 옮긴다."""
        if node is None:
            return
        if self.head is None or node is self.head:
            return
        if node.prev is not None:
            node.prev.next = node.next
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = None
        node.next = self.head
        self.head.prev = node
        self.head = node
