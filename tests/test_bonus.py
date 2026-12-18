"""보너스 자료구조와 기본 기능의 회귀 테스트."""

import unittest

from bonus.dynamic_array import DynamicArray
from bonus.binary_tree import BinaryTree
from bonus.binary_search_tree import BinarySearchTree
from bonus.pubsub import PubSub
from bonus.extended_redis import ExtendedMiniRedis
from mini_redis import MiniRedis


class DynamicArrayTests(unittest.TestCase):
    def test_growth_and_order(self) -> None:
        array: DynamicArray[int] = DynamicArray(1)
        for i in range(10):
            array.append(i)
        self.assertEqual(list(array), list(range(10)))
        self.assertEqual(array.capacity, 16)
        self.assertEqual(array[-1], 9)

    def test_insert_pop_and_replace(self) -> None:
        array: DynamicArray[int] = DynamicArray(2)
        array.append(1)
        array.append(3)
        array.insert(1, 2)
        array[0] = 4
        self.assertEqual(list(array), [4, 2, 3])
        self.assertEqual(array.pop(1), 2)
        self.assertEqual(array.pop(), 3)
        self.assertEqual(list(array), [4])

    def test_boundaries(self) -> None:
        array: DynamicArray[int] = DynamicArray()
        with self.assertRaises(IndexError):
            array.pop()
        with self.assertRaises(IndexError):
            array.insert(1, 1)
        with self.assertRaises(ValueError):
            DynamicArray(0)

    def test_none_and_reference_values(self) -> None:
        array = DynamicArray(1)
        value = []
        array.append(value)
        array.append(None)
        self.assertIs(array[0], value)
        self.assertIsNone(array.pop())


class TreeTests(unittest.TestCase):
    def test_binary_tree_traversals(self) -> None:
        tree: BinaryTree[int] = BinaryTree()
        self.assertEqual(tree.levelorder(), [])
        for value in range(1, 8):
            tree.insert(value)
        self.assertEqual(tree.preorder(), [1, 2, 4, 5, 3, 6, 7])
        self.assertEqual(tree.inorder(), [4, 2, 5, 1, 6, 3, 7])
        self.assertEqual(tree.postorder(), [4, 5, 2, 6, 7, 3, 1])
        self.assertEqual(tree.levelorder(), list(range(1, 8)))

    def test_bst_insert_search_duplicate(self) -> None:
        tree = BinarySearchTree()
        for value in (5, 3, 7, 2, 4, 6, 8, 5):
            tree.insert(value)
        self.assertEqual(tree.inorder(), [2, 3, 4, 5, 6, 7, 8])
        self.assertIsNotNone(tree.search(4))
        self.assertIsNone(tree.search(99))

    def test_bst_delete_all_cases(self) -> None:
        tree = BinarySearchTree()
        for value in (5, 3, 7, 2, 4, 6, 8):
            tree.insert(value)
        self.assertTrue(tree.delete(2))  # 자식 노드가 없는 경우
        self.assertTrue(tree.delete(3))  # 자식 노드가 하나인 경우
        self.assertTrue(tree.delete(5))  # 자식 노드가 두 개이며 루트 노드인 경우
        self.assertFalse(tree.delete(99))
        self.assertEqual(tree.inorder(), [4, 6, 7, 8])
        for value in (4, 6, 7, 8):
            self.assertTrue(tree.delete(value))
        self.assertIsNone(tree.root)


class PubSubTests(unittest.TestCase):
    def test_delivery_and_unsubscribe(self) -> None:
        broker = PubSub()
        self.assertEqual(broker.publish("news", "before"), 0)
        self.assertEqual(broker.subscribe("news", "alice"), 1)
        self.assertEqual(broker.subscribe("news", "alice"), 1)
        self.assertEqual(broker.subscribe("news", "bob"), 2)
        self.assertEqual(broker.publish("news", "first"), 2)
        self.assertEqual(broker.unsubscribe("news", "alice"), 1)
        self.assertEqual(broker.publish("news", "second"), 1)
        self.assertEqual(broker.read("alice"), [("news", "first")])
        self.assertEqual(broker.read("alice"), [])
        self.assertEqual(broker.read("bob"), [("news", "first"), ("news", "second")])
        self.assertEqual(broker.unsubscribe("news", "bob"), 0)
        self.assertFalse(broker.channels.contains("news"))

    def test_channel_isolation_and_multiple_subscriptions(self) -> None:
        broker = PubSub()
        broker.subscribe("a", "user")
        broker.subscribe("b", "user")
        broker.subscribe("b", "other")
        broker.publish("a", "one")
        broker.publish("b", "two")
        self.assertEqual(broker.read("user"), [("a", "one"), ("b", "two")])
        self.assertEqual(broker.read("other"), [("b", "two")])
        self.assertEqual(broker.read("missing"), [])

    def test_extended_cli_and_base_state(self) -> None:
        redis = ExtendedMiniRedis()
        self.assertIsInstance(redis, MiniRedis)
        self.assertEqual(redis.execute("SET", ["key", "value"]), "OK")
        self.assertEqual(redis.execute("SUBSCRIBE", ["news", "key"]), "(integer) 1")
        self.assertEqual(redis.execute("PUBLISH", ["news", "hello"]), "(integer) 1")
        self.assertEqual(redis.execute("READ", ["key"]), '1) "news" "hello"')
        self.assertEqual(redis.execute("READ", ["key"]), "(empty array)")
        self.assertEqual(redis.execute("GET", ["key"]), '"value"')
        self.assertEqual(redis.execute("DBSIZE", []), "(integer) 1")
        self.assertIn("wrong number", redis.execute("PUBLISH", ["news"]))
        self.assertIn("unknown command", MiniRedis().execute("READ", ["key"]))


if __name__ == "__main__":
    unittest.main()
