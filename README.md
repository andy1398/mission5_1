# Mini Redis

Python 3.8+로 구현한 CLI 기반 Mini Redis 학습 프로젝트입니다. 해시맵(체이닝), 이중 연결 리스트(LRU), 최소 힙(TTL)을 직접 구현했습니다.

## 실행

```bash
python main.py
```

## 명령어 예시

```text
mini-redis> SET name "hello world"
OK
mini-redis> GET name
"hello world"
mini-redis> EXISTS name
(integer) 1
mini-redis> EXPIRE name 60
(integer) 1
mini-redis> TTL name
(integer) 59
mini-redis> DBSIZE
(integer) 1
mini-redis> KEYS
1) "name"
mini-redis> DEL name
(integer) 1
mini-redis> GET name
(nil)
mini-redis> CONFIG SET MAXMEMORY 100
OK
mini-redis> INFO MEMORY
used_memory:0
maxmemory:100
evicted_keys:0
mini-redis> quit
```

TTL 값은 명령 실행 시점에 따라 달라집니다. 정수 결과는 `(integer) N`, 문자열은 따옴표로 감싼 값, 없는 키의 GET은 `(nil)`, 빈 KEYS는 `(empty array)`로 출력됩니다.

## 지원 명령어

| 명령 | 동작 |
| --- | --- |
| `SET key value` | 문자열 저장; 기존 TTL 제거 |
| `GET key` | 조회 및 LRU 최근 사용 갱신 |
| `DEL key` | 키 삭제 |
| `EXISTS key` | 존재 여부 |
| `DBSIZE` | 활성 키 개수 |
| `KEYS` | 키 목록 (교육용 정렬 출력) |
| `EXPIRE key seconds` | TTL 설정; 0 이하일 때 즉시 삭제 |
| `TTL key` | 남은 초; -1 무기한, -2 키 없음 |
| `CONFIG SET MAXMEMORY bytes` | 0은 무제한, 양수는 제한 |
| `INFO MEMORY` | 사용 바이트 수, 제한, LRU 제거 개수 |
| `exit` / `quit` | CLI 종료 |

잘못된 인자 개수나 정수가 아닌 TTL·메모리 값은 에러 문자열을 반환합니다.

## 테스트

```bash
python -m unittest discover -s tests -v
```

기본 기능, 출력 포맷, TTL 무효화, 만료, 재생성, LRU, UTF-8 메모리 계산과 자료구조 연산을 검증합니다.

## 파일 역할

| 파일 | 기능 |
| --- | --- |
| `main.py` | CLI 입력과 파싱 |
| `mini_redis.py` | 명령어 분배, 포맷, 상태 관리 |
| `string_commands.py` | 문자열 명령 |
| `memory.py` | 메모리 사용량과 LRU 제거 |
| `ttl.py` | TTL 관리 |
| `errors.py` | 공통 오류 출력 |
| `hashmap.py` | 체이닝 해시맵 및 확장 |
| `doubly_linked_list.py` | LRU 연결 리스트 |
| `min_heap.py` | TTL 만료 시각 최소 힙 |
| `tests/` | 단위 및 회귀 테스트 |

## 구현 범위와 주의점

- 사용 메모리는 **키와 값의 UTF-8 바이트 길이 합계**로 계산하며 Python 객체 오버헤드는 제외합니다.
- TTL 만료 처리는 명령 실행 전에 수행합니다. 백그라운드 만료 스레드는 없습니다.
- 힙에는 갱신 이전의 TTL 기록이 남을 수 있지만 버전 토큰을 비교해 무시합니다.
- 학습용 단일 프로세스이며 실제 Redis 프로토콜 서버나 완전한 redis-cli 호환 구현이 아닙니다.
- 동적 배열, 트리, Pub/Sub 등의 보너스 항목은 포함하지 않았습니다.
