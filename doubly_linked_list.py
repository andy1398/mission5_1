"""O(1) LRU 갱신을 위한 이중 연결 리스트 구현 예정."""


class Node:
    """prev, next, data를 저장하는 연결 리스트 노드."""

    def __init__(self, data):
        self.prev = None
        self.next = None
        self.data = data


class DoublyLinkedList:
    """노드 삽입, 삭제, 맨 앞으로 이동을 담당할 예정."""

    pass
