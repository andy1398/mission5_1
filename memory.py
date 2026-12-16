"""메모리 사용량 및 LRU 자동 제거 정책을 담당한다.

사용량은 키·값의 UTF-8 바이트 길이 합산으로 계산한다.
maxmemory가 0이면 제한이 없으며, 초과할 경우 LRU 꼬리부터 제거한다.
"""


class MemoryManager:
    """메모리 설정·조회·초과 시 제거를 담당하는 처리기."""

    def __init__(self, redis):
        self.redis = redis

    def entry_size(self, key, value):
        """한 엔트리의 UTF-8 바이트 크기를 계산한다."""
        raise NotImplementedError

    def config_set_maxmemory(self, bytes_limit):
        """0 이상의 바이트 제한을 설정하고 필요한 경우 제거를 수행한다."""
        raise NotImplementedError

    def info_memory(self):
        """used_memory, maxmemory, evicted_keys를 출력 형식으로 반환한다."""
        raise NotImplementedError

    def evict_if_needed(self):
        """메모리 제한을 만족할 때까지 가장 오래 사용하지 않은 키를 제거한다."""
        raise NotImplementedError
