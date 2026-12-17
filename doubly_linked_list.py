"""최근 사용한 키는 앞(head), 오래된 키는 뒤(tail)에 둔다."""


class Node:
    def __init__(self, data):
        self.prev = None
        self.next = None
        self.data = data


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def insert_front(self, data):
        """앞에 새 노드를 추가한다."""
        node = Node(data)
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node
        self._size += 1
        return node

    def insert_back(self, data):
        """뒤에 새 노드를 추가한다."""
        node = Node(data)
        node.prev = self.tail
        if self.tail is not None:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node
        self._size += 1
        return node

    def remove_front(self):
        if self.head is None:
            return None
        node = self.head
        self.remove_node(node)
        return node

    def remove_back(self):
        if self.tail is None:
            return None
        node = self.tail
        self.remove_node(node)
        return node

    def remove_node(self, node):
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

    def move_to_front(self, node):
        """기존 노드를 제거하지 않고 맨 앞으로 옮긴다."""
        if node is None:
            return
        if node is self.head:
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
