"""내장 dict/set 대신 체이닝 방식 해시맵을 직접 구현한다.

버킷은 배열로 보관하고 동일 해시 인덱스의 항목은 연결 구조로 연결한다.
로드 팩터가 0.75를 초과하면 버킷 수를 두 배로 늘리고 재배치한다.
"""


class HashEntry:
    """해시 버킷의 한 항목: key, value, next."""

    def __init__(self, key, value, next_entry=None):
        self.key = key
        self.value = value
        self.next = next_entry


class HashMap:
    """문자열 키의 해싱·충돌 처리·리사이징을 담당한다."""

    def __init__(self, initial_capacity=8):
        self.capacity = initial_capacity
        self.buckets = [None] * initial_capacity
        self._size = 0

    def _hash(self, key):
        """키 문자열을 버킷 인덱스로 변환하는 해시 함수를 구현한다."""
        raise NotImplementedError

    def _resize(self):
        """로드 팩터 초과 시 버킷을 두 배로 늘리고 항목을 재배치한다."""
        raise NotImplementedError

    def put(self, key, value):
        """새 키를 저장하거나 기존 키의 값을 덮어쓴다."""
        raise NotImplementedError

    def get(self, key):
        """키에 대응하는 값을 조회한다."""
        raise NotImplementedError

    def remove(self, key):
        """키 항목을 제거한다."""
        raise NotImplementedError

    def contains(self, key):
        """키 존재 여부를 확인한다."""
        raise NotImplementedError

    def keys(self):
        """모든 키를 순회해 목록으로 반환한다."""
        raise NotImplementedError

    def size(self):
        """현재 저장된 항목 수를 반환한다."""
        raise NotImplementedError
