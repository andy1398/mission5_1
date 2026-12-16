"""TTL 만료 예정 시각을 관리하는 최소 힙을 직접 구현한다.

완전 이진 트리를 배열로 표현하고, 부모·자식 간 대소 관계를 유지한다.
가장 빠른 만료 시각은 항상 루트에서 확인할 수 있어야 한다.
"""


class MinHeap:
    """push, pop, peek 및 heapify를 제공하는 최소 힙."""

    def __init__(self):
        self.items = []

    def push(self, item):
        """요소를 삽입하고 위로 올리며 최소 힙 속성을 복구한다."""
        raise NotImplementedError

    def pop(self):
        """루트(최솟값)를 제거하고 최소 힙 속성을 복구한다."""
        raise NotImplementedError

    def peek(self):
        """최소 요소를 제거하지 않고 반환한다."""
        raise NotImplementedError

    def size(self):
        """현재 힙에 들어 있는 요소 수를 반환한다."""
        raise NotImplementedError

    def _heapify_up(self, index):
        """삽입된 요소를 부모와 비교하며 위쪽으로 이동시킨다."""
        raise NotImplementedError

    def _heapify_down(self, index):
        """루트에서 자식과 비교하며 아래쪽으로 이동시킨다."""
        raise NotImplementedError
