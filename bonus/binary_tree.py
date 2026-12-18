"""일반 이진 트리: 레벨 순서 삽입과 네 가지 순회."""

from __future__ import annotations

from typing import Generic, List, Optional, TypeVar
from bonus.dynamic_array import DynamicArray

T = TypeVar("T")


# 이진 트리의 값과 왼쪽 및 오른쪽 자식 노드를 저장하는 클래스.
class TreeNode(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value
        self.left: Optional[TreeNode[T]] = None
        self.right: Optional[TreeNode[T]] = None


# 이진 트리의 노드 삽입과 순회를 구현하는 클래스.
class BinaryTree(Generic[T]):
    def __init__(self) -> None:
        self.root: Optional[TreeNode[T]] = None

    def insert(self, value: T) -> TreeNode[T]:
        node = TreeNode(value)
        if self.root is None:
            self.root = node
            return node
        queue: DynamicArray[TreeNode[T]] = DynamicArray()
        queue.append(self.root)
        index = 0
        while index < len(queue):
            current = queue[index]
            index += 1
            if current.left is None:
                current.left = node
                return node
            queue.append(current.left)
            if current.right is None:
                current.right = node
                return node
            queue.append(current.right)
        return node

    def _traverse(self, order: str) -> List[T]:
        result: List[T] = []

        def visit(node: Optional[TreeNode[T]]) -> None:
            if node is None:
                return
            if order == "pre":
                result.append(node.value)
            visit(node.left)
            if order == "in":
                result.append(node.value)
            visit(node.right)
            if order == "post":
                result.append(node.value)

        visit(self.root)
        return result

    def preorder(self) -> List[T]:
        return self._traverse("pre")

    def inorder(self) -> List[T]:
        return self._traverse("in")

    def postorder(self) -> List[T]:
        return self._traverse("post")

    def levelorder(self) -> List[T]:
        if self.root is None:
            return []
        queue: DynamicArray[TreeNode[T]] = DynamicArray()
        queue.append(self.root)
        result: List[T] = []
        index = 0
        while index < len(queue):
            node = queue[index]
            index += 1
            result.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        return result
