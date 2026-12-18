"""Regression tests for Mini Redis commands and handwritten data structures."""

import unittest
from unittest.mock import patch

from doubly_linked_list import DoublyLinkedList
from hashmap import HashMap
from main import parse_command
from min_heap import MinHeap
from mini_redis import MiniRedis


class CommandTests(unittest.TestCase):
    def setUp(self) -> None:
        self.redis = MiniRedis()

    def run_command(self, command: str, *args: str) -> str:
        return self.redis.execute(command, list(args))

    def test_cli_output_and_empty_value(self) -> None:
        self.assertEqual(self.run_command("GET", "missing"), "(nil)")
        self.assertEqual(self.run_command("KEYS"), "(empty array)")
        self.assertEqual(self.run_command("SET", "a", ""), "OK")
        self.assertEqual(self.run_command("GET", "a"), '""')
        self.assertEqual(self.run_command("EXISTS", "a"), "(integer) 1")
        self.assertEqual(self.run_command("DBSIZE"), "(integer) 1")
        self.assertEqual(self.run_command("DEL", "a"), "(integer) 1")
        self.assertEqual(self.run_command("DEL", "a"), "(integer) 0")

    def test_keys_and_escaped_output(self) -> None:
        self.run_command("SET", "z", "hello\nworld")
        self.run_command("SET", "a", 'say "yes"')
        self.assertEqual(self.run_command("GET", "z"), '"hello\\nworld"')
        self.assertEqual(self.run_command("GET", "a"), '"say \\"yes\\""')
        self.assertEqual(self.run_command("KEYS"), '1) "a"\n2) "z"')

    def test_validation_and_parsing(self) -> None:
        self.assertEqual(parse_command('set key "hello world"'), ("SET", ["key", "hello world"]))
        self.assertEqual(self.run_command("SET", "key"), "(error) ERR wrong number of arguments for 'set' command")
        self.assertEqual(self.run_command("EXPIRE", "a", "abc"), "(error) ERR value is not an integer or out of range")
        self.assertEqual(self.run_command("CONFIG", "SET", "MAXMEMORY", "-1"),
                         "(error) ERR value is not an integer or out of range")
        self.assertIn("unknown command", self.run_command("BAD"))

    def test_ttl_with_simulated_clock(self) -> None:
        with patch("mini_redis.time.time", return_value=100.0), patch("ttl.time.time", return_value=100.0):
            self.run_command("SET", "a", "value")
            self.assertEqual(self.run_command("TTL", "a"), "(integer) -1")
            self.assertEqual(self.run_command("EXPIRE", "a", "10"), "(integer) 1")
            self.assertEqual(self.run_command("TTL", "a"), "(integer) 10")
        with patch("mini_redis.time.time", return_value=111.0), patch("ttl.time.time", return_value=111.0):
            self.assertEqual(self.run_command("GET", "a"), "(nil)")
            self.assertEqual(self.run_command("TTL", "a"), "(integer) -2")
            self.assertEqual(self.redis.used_memory, 0)

    def test_replaced_ttl_does_not_delete_new_value(self) -> None:
        with patch("mini_redis.time.time", return_value=100.0), patch("ttl.time.time", return_value=100.0):
            self.run_command("SET", "key", "old")
            self.run_command("EXPIRE", "key", "5")
            self.run_command("SET", "key", "new")
            self.assertEqual(self.run_command("TTL", "key"), "(integer) -1")
        with patch("mini_redis.time.time", return_value=110.0), patch("ttl.time.time", return_value=110.0):
            self.assertEqual(self.run_command("GET", "key"), '"new"')

    def test_recreated_key_with_same_expiration_time(self) -> None:
        with patch("mini_redis.time.time", return_value=100.0), patch("ttl.time.time", return_value=100.0):
            self.run_command("SET", "key", "old")
            self.run_command("EXPIRE", "key", "10")
            self.run_command("DEL", "key")
            self.run_command("SET", "key", "new")
            self.run_command("EXPIRE", "key", "10")
        with patch("mini_redis.time.time", return_value=105.0), patch("ttl.time.time", return_value=105.0):
            self.assertEqual(self.run_command("TTL", "key"), "(integer) 5")
        with patch("mini_redis.time.time", return_value=111.0), patch("ttl.time.time", return_value=111.0):
            self.assertEqual(self.run_command("GET", "key"), "(nil)")

    def test_immediate_expiration_and_nonexistent_key(self) -> None:
        self.assertEqual(self.run_command("EXPIRE", "none", "5"), "(integer) 0")
        self.run_command("SET", "key", "value")
        self.assertEqual(self.run_command("EXPIRE", "key", "0"), "(integer) 1")
        self.assertEqual(self.run_command("EXISTS", "key"), "(integer) 0")

    def test_memory_lru_and_oom(self) -> None:
        self.run_command("CONFIG", "SET", "MAXMEMORY", "4")
        self.run_command("SET", "a", "1")
        self.run_command("SET", "b", "2")
        self.run_command("GET", "a")  # b is now LRU
        self.run_command("SET", "c", "3")
        self.assertEqual(self.run_command("EXISTS", "b"), "(integer) 0")
        self.assertEqual(self.run_command("EXISTS", "a"), "(integer) 1")
        self.assertEqual(self.run_command("EXISTS", "c"), "(integer) 1")
        self.assertEqual(self.redis.evicted_keys, 1)
        self.assertEqual(self.redis.used_memory, 4)
        self.assertIn("evicted_keys:1", self.run_command("INFO", "MEMORY"))
        self.assertIn("OOM", self.run_command("SET", "huge", "value"))
        self.assertEqual(self.redis.used_memory, 4)

    def test_unicode_memory_and_overwrite(self) -> None:
        self.run_command("SET", "가", "나")
        self.assertEqual(self.redis.used_memory, 6)
        self.run_command("SET", "가", "x")
        self.assertEqual(self.redis.used_memory, 4)
        self.run_command("DEL", "가")
        self.assertEqual(self.redis.used_memory, 0)


class StructureTests(unittest.TestCase):
    def test_hashmap_collision_resize_and_remove(self) -> None:
        mapping: HashMap[int] = HashMap(initial_capacity=2)
        for index in range(25):
            mapping.put("key" + str(index), index)
        self.assertEqual(mapping.size(), 25)
        for index in range(25):
            self.assertEqual(mapping.get("key" + str(index)), index)
        mapping.put("key0", 99)
        self.assertEqual(mapping.size(), 25)
        self.assertEqual(mapping.remove("key0"), 99)
        self.assertFalse(mapping.contains("key0"))

    def test_doubly_linked_list(self) -> None:
        linked = DoublyLinkedList()
        a = linked.insert_front("a")
        b = linked.insert_back("b")
        c = linked.insert_back("c")
        linked.move_to_front(c)
        self.assertEqual(linked.head.data, "c")
        self.assertEqual(linked.tail.data, "b")
        linked.remove_node(a)
        self.assertEqual(linked.remove_back().data, "b")
        self.assertEqual(linked.remove_front().data, "c")
        self.assertIsNone(linked.head)
        self.assertIsNone(linked.tail)

    def test_heap_order_and_empty(self) -> None:
        heap = MinHeap()
        self.assertIsNone(heap.pop())
        for value in [5, 1, 3, 2]:
            heap.push((float(value), str(value), 0))
        self.assertEqual([heap.pop()[0] for _ in range(4)], [1.0, 2.0, 3.0, 5.0])
        self.assertIsNone(heap.peek())


if __name__ == "__main__":
    unittest.main()
