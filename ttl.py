"""TTL 명령어와 만료 처리를 담당한다.

만료 시각은 최소 힙에 (expire_at, key, version) 형태로 추적할 수 있다.
힙의 오래된 기록은 Entry.version 등을 통해 무효화할 수 있다.
"""


class TTLManager:
    """EXPIRE와 TTL 명령어 및 키 만료 검사를 담당한다."""

    def __init__(self, redis):
        self.redis = redis

    def expire(self, key, seconds):
        """키에 만료 시간을 설정하고 힙에 만료 정보를 추가한다."""
        raise NotImplementedError

    def ttl(self, key):
        """남은 만료 초를 반환한다. 키 없음은 -2, 만료 미설정은 -1."""
        raise NotImplementedError

    def is_expired(self, key):
        """키의 만료 시각을 확인하여 만료 여부를 판단한다."""
        raise NotImplementedError
