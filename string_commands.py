"""String 타입 명령어를 정의한다.

실제 값은 Redis 저장소의 해시맵을 사용한다. SET/GET의 성공 시
LRU를 갱신하고, 키 접근 전에 만료 여부를 확인하도록 구현한다.
"""


class StringCommands:
    """SET, GET, DEL, EXISTS, DBSIZE, KEYS 명령어 처리기."""

    def __init__(self, redis):
        self.redis = redis

    def set(self, key, value):
        """키에 값을 저장하며, 기존 TTL을 초기화하고 메모리 제한을 적용한다."""
        raise NotImplementedError

    def get(self, key):
        """키를 조회하고, 조회 성공 시에만 LRU 사용 순서를 갱신한다."""
        raise NotImplementedError

    def delete(self, key):
        """키와 연결된 LRU/TTL 정보를 함께 삭제한다."""
        raise NotImplementedError

    def exists(self, key):
        """만료 여부 확인 후 키의 존재 여부를 반환한다."""
        raise NotImplementedError

    def dbsize(self):
        """만료된 키를 제외한 현재 키 개수를 반환한다."""
        raise NotImplementedError

    def keys(self):
        """만료된 키를 제외한 모든 키 목록을 반환한다(패턴 매칭 없음)."""
        raise NotImplementedError
