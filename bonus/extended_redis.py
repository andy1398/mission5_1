"""기존 MiniRedis를 상속하고 Pub/Sub 명령만 추가한다."""

from __future__ import annotations

from typing import Dict, List
from errors import wrong_number_of_arguments
from mini_redis import MiniRedis, bulk_string, integer
from bonus.pubsub import PubSub


# 기본 Mini Redis에 발행 및 구독 기능을 확장하는 클래스.
class ExtendedMiniRedis(MiniRedis):
    def __init__(self) -> None:
        super().__init__()
        self.pubsub = PubSub()

    def execute(self, command: str, args: List[str]) -> str:
        command = command.upper()
        counts: Dict[str, int] = {
            "SUBSCRIBE": 2, "UNSUBSCRIBE": 2, "PUBLISH": 2, "READ": 1,
        }
        if command not in counts:
            return super().execute(command, args)
        self.purge_expired()
        if len(args) != counts[command]:
            return wrong_number_of_arguments(command)
        if command == "SUBSCRIBE":
            return integer(self.pubsub.subscribe(args[0], args[1]))
        if command == "UNSUBSCRIBE":
            return integer(self.pubsub.unsubscribe(args[0], args[1]))
        if command == "PUBLISH":
            return integer(self.pubsub.publish(args[0], args[1]))
        messages = self.pubsub.read(args[0])
        if not messages:
            return "(empty array)"
        return "\n".join(
            str(i) + ") " + bulk_string(channel) + " " + bulk_string(message)
            for i, (channel, message) in enumerate(messages, 1)
        )
