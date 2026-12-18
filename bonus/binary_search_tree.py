"""정수 이진 탐색 트리: 삽입, 탐색, 삭제. 중복 값은 저장하지 않는다."""

from __future__ import annotations

from typing import Optional
from bonus.binary_tree import BinaryTree, TreeNode


# 값의 크기에 따라 노드를 배치하여 탐색, 삽입, 삭제를 수행하는 클래스.
class BinarySearchTree(BinaryTree[int]):
    def insert(self, value: int) -> TreeNode[int]:
        if self.root is None:
            self.root = TreeNode(value)
            return self.root
        current = self.root
        while True:
            if value == current.value:
                return current
            if value < current.value:
                if current.left is None:
                    current.left = TreeNode(value)
                    return current.left
                current = current.left
            else:
                if current.right is None:
                    current.right = TreeNode(value)
                    return current.right
                current = current.right

    def search(self, value: int) -> Optional[TreeNode[int]]:
        current = self.root
        while current is not None:
            if value == current.value:
                return current
            current = current.left if value < current.value else current.right
        return None

    def delete(self, value: int) -> bool:
        if self.search(value) is None:
            return False

        def remove(node: Optional[TreeNode[int]], target: int) -> Optional[TreeNode[int]]:
            if node is None:
                return None
            if target < node.value:
                node.left = remove(node.left, target)
            elif target > node.value:
                node.right = remove(node.right, target)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                # 오른쪽 서브트리의 최솟값으로 교체한다.
                successor = node.right
                while successor.left is not None:
                    successor = successor.left
                node.value = successor.value
                node.right = remove(node.right, successor.value)
            return node

        self.root = remove(self.root, value)
        return True
