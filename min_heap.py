"""리스트로 만든 최소 힙. 가장 작은 만료 시각이 맨 앞에 온다."""


class MinHeap:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)
        index = len(self.items) - 1
        self._heapify_up(index)

    def pop(self):
        if len(self.items) == 0:
            return None
        smallest = self.items[0]
        last = self.items.pop()
        if len(self.items) > 0:
            self.items[0] = last
            self._heapify_down(0)
        return smallest

    def peek(self):
        if len(self.items) == 0:
            return None
        return self.items[0]

    def size(self):
        return len(self.items)

    def _heapify_up(self, index):
        """부모가 더 크면 교환하며 올라간다."""
        while index > 0:
            parent = (index - 1) // 2
            if self.items[parent] <= self.items[index]:
                break
            temp = self.items[parent]
            self.items[parent] = self.items[index]
            self.items[index] = temp
            index = parent

    def _heapify_down(self, index):
        """작은 자식과 교환하며 내려간다."""
        count = len(self.items)
        while True:
            left = index * 2 + 1
            right = index * 2 + 2
            smallest = index
            if left < count:
                if self.items[left] < self.items[smallest]:
                    smallest = left
            if right < count:
                if self.items[right] < self.items[smallest]:
                    smallest = right
            if smallest == index:
                break
            temp = self.items[index]
            self.items[index] = self.items[smallest]
            self.items[smallest] = temp
            index = smallest
