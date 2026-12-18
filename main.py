"""Interactive command-line entry point for Mini Redis."""

from __future__ import annotations

import shlex
from typing import List, Tuple

from mini_redis import MiniRedis


def parse_command(line: str) -> Tuple[str, List[str]]:
    """Split on whitespace except inside quotes."""
    parts: List[str] = shlex.split(line)
    if not parts:
        return "", []
    return parts[0].upper(), parts[1:]


def main() -> None:
    redis: MiniRedis = MiniRedis()
    print("Mini Redis 시작! 종료: exit 또는 quit")
    while True:
        try:
            line: str = input("mini-redis> ")
            command, args = parse_command(line)
            if not command:
                continue
            if command in ("EXIT", "QUIT"):
                break
            print(redis.execute(command, args))
        except (EOFError, KeyboardInterrupt):
            print()
            break
        except ValueError:
            print("(error) ERR invalid quoted string")


if __name__ == "__main__":
    main()
