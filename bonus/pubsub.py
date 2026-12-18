"""프로세스 내부 채널 구독과 메시지 전달. 기본 해시맵을 재사용한다."""

from __future__ import annotations

from typing import List, Optional, Tuple
from hashmap import HashMap
from bonus.dynamic_array import DynamicArray

Message = Tuple[str, str]


# 채널 구독과 메시지 발행 및 수신을 관리하는 클래스.
class PubSub:
    def __init__(self) -> None:
        self.channels: HashMap[DynamicArray[str]] = HashMap()
        self.inboxes: HashMap[DynamicArray[Message]] = HashMap()

    def subscribe(self, channel: str, subscriber: str) -> int:
        members = self.channels.get(channel)
        if members is None:
            members = DynamicArray()
            self.channels.put(channel, members)
        if subscriber not in members:
            members.append(subscriber)
        if not self.inboxes.contains(subscriber):
            self.inboxes.put(subscriber, DynamicArray())
        return len(members)

    def unsubscribe(self, channel: str, subscriber: str) -> int:
        members = self.channels.get(channel)
        if members is None:
            return 0
        for index, member in enumerate(members):
            if member == subscriber:
                members.pop(index)
                break
        count = len(members)
        if count == 0:
            self.channels.remove(channel)
        return count

    def publish(self, channel: str, message: str) -> int:
        members = self.channels.get(channel)
        if members is None:
            return 0
        for subscriber in members:
            inbox = self.inboxes.get(subscriber)
            if inbox is not None:
                inbox.append((channel, message))
        return len(members)

    def read(self, subscriber: str) -> List[Message]:
        """대기 중인 메시지를 반환하고 수신함을 비운다."""
        inbox: Optional[DynamicArray[Message]] = self.inboxes.get(subscriber)
        if inbox is None:
            return []
        result = list(inbox)
        self.inboxes.put(subscriber, DynamicArray())
        return result
