"""체이닝 방식 해시맵. 충돌한 항목은 연결 리스트로 저장한다."""


class HashEntry:
    def __init__(self, key, value, next_entry=None):
        self.key = key
        self.value = value
        self.next = next_entry


class HashMap:
    def __init__(self, initial_capacity=8):
        self.capacity = initial_capacity
        self.buckets = [None] * initial_capacity
        self._size = 0

    def _hash(self, key):
        """문자열의 글자 코드를 더해 버킷 위치를 계산한다."""
        total = 0
        for char in key:
            number = ord(char)
            total = total + number
        index = total % self.capacity
        return index

    def _resize(self):
        """버킷 크기를 두 배로 늘리고 기존 데이터를 다시 넣는다."""
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [None] * self.capacity
        self._size = 0
        for bucket in old_buckets:
            current = bucket
            while current is not None:
                self.put(current.key, current.value)
                current = current.next

    def put(self, key, value):
        """기존 키는 덮어쓰고, 새 키는 해당 버킷 앞에 추가한다."""
        index = self._hash(key)
        current = self.buckets[index]
        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next
        old_head = self.buckets[index]
        new_entry = HashEntry(key, value, old_head)
        self.buckets[index] = new_entry
        self._size += 1
        load_factor = self._size / self.capacity
        if load_factor > 0.75:
            self._resize()

    def get(self, key):
        """연결 리스트를 따라가며 키를 찾는다."""
        index = self._hash(key)
        current = self.buckets[index]
        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def remove(self, key):
        """버킷에서 해당 키를 제거한다."""
        index = self._hash(key)
        current = self.buckets[index]
        previous = None
        while current is not None:
            if current.key == key:
                if previous is None:
                    self.buckets[index] = current.next
                else:
                    previous.next = current.next
                self._size -= 1
                return current.value
            previous = current
            current = current.next
        return None

    def contains(self, key):
        value = self.get(key)
        if value is None:
            return False
        return True

    def keys(self):
        result = []
        for bucket in self.buckets:
            current = bucket
            while current is not None:
                result.append(current.key)
                current = current.next
        return result

    def size(self):
        return self._size
