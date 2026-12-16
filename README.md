# Mini Redis

Python 3.8+ 기반 CLI Mini Redis 학습 프로젝트입니다.

> **현재 상태: 설계용 뼈대만 작성됨.** 함수 이름, 클래스, 필드, 설명(docstring)이 정의되어 있습니다. 명령어 실행과 자료구조 알고리즘은 아직 구현되지 않았고, 호출하면 `NotImplementedError`가 발생합니다.

## 파일 구조와 역할

| 파일 | 역할 |
| --- | --- |
| `main.py` | CLI 진입점, 명령어 파싱, REPL 반복 |
| `mini_redis.py` | 저장소의 전체 상태와 자료구조 간 일관성 조율 |
| `string_commands.py` | SET, GET, DEL, EXISTS, DBSIZE, KEYS |
| `memory.py` | maxmemory, used_memory, evicted_keys, LRU 자동 제거 |
| `ttl.py` | EXPIRE, TTL, 만료 여부 검사 |
| `errors.py` | 표준 에러 문자열 |
| `hashmap.py` | 해시 함수, 체이닝, 로드 팩터 기반 확장 |
| `doubly_linked_list.py` | 최근 사용 순서 추적을 위한 O(1) 노드 연산 |
| `min_heap.py` | 만료 시각 우선순위 처리 |

## 자료구조 관계

- **HashMap**: 실제 `key → Entry` 데이터를 보관합니다.
- **DoublyLinkedList**: 최근 사용한 키를 앞쪽에 놓고 가장 오래된 키를 뒤쪽에 둡니다.
- **MinHeap**: 키별 만료 시각을 최소 힙으로 추적합니다.
- **MiniRedis**: 세 구조를 연결하여 SET/GET/DEL, LRU, TTL을 함께 처리합니다.

## 단계별 구현 제안

1. `doubly_linked_list.py` 기본 연산
2. `hashmap.py` 해싱·체이닝·확장
3. `min_heap.py` 삽입·삭제·정렬 복구
4. `mini_redis.py`의 데이터·메모리·만료 상태 관리
5. String, Memory, TTL 명령어와 에러 처리
6. `main.py` REPL 연결 및 테스트

## 실행(구현 완료 후)

```bash
python main.py
```
