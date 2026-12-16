"""LRU 사용 순서를 기록하는 이중 연결 리스트.

앞(head)은 최근 사용, 뒤(tail)는 오래 사용하지 않은 키로 정한다.
노드 참조가 주어졌을 때 삽입·삭제·이동을 O(1)에 처리하도록 구현한다.
"""


class Node:
    """양쪽 이웃 노드와 보관 데이터를 갖는 리스트 노드."""

    def __init__(self, data):
        self.prev = None
        self.next = None
        self.data = data


class DoublyLinkedList:
    """LRU 순서 갱신용 양방향 연결 리스트."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def insert_front(self, data):
        """맨 앞에 새 노드를 삽입하고 노드를 반환한다."""
        raise NotImplementedError

    def insert_back(self, data):
        """맨 뒤에 새 노드를 삽입하고 노드를 반환한다."""
        raise NotImplementedError

    def remove_front(self):
        """맨 앞 노드를 제거한다."""
        raise NotImplementedError

    def remove_back(self):
        """맨 뒤 노드를 제거한다(LRU 제거의 기본 연산)."""
        raise NotImplementedError

    def remove_node(self, node):
        """노드 참조를 이용해 중간 탐색 없이 해당 노드를 제거한다."""
        raise NotImplementedError

    def move_to_front(self, node):
        """기존 노드를 맨 앞으로 이동하여 최근 사용으로 표시한다."""
        raise NotImplementedError
