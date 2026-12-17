# Mini Redis

Python 3.8+로 만든 간단한 CLI Mini Redis 학습 프로젝트입니다.

## 실행

```bash
python main.py
```

## 사용 예시

```text
mini-redis> SET name "hello world"
OK
mini-redis> GET name
hello world
mini-redis> EXISTS name
1
mini-redis> EXPIRE name 60
1
mini-redis> TTL name
59
mini-redis> DBSIZE
1
mini-redis> KEYS
name
mini-redis> DEL name
1
mini-redis> CONFIG SET MAXMEMORY 100
OK
mini-redis> INFO MEMORY
used_memory:0
maxmemory:100
evicted_keys:0
mini-redis> exit
```

## 파일 설명

| 파일 | 기능 |
| --- | --- |
| `main.py` | CLI 입력/출력 |
| `mini_redis.py` | 명령어 분배 및 상태 관리 |
| `string_commands.py` | SET, GET, DEL, EXISTS, DBSIZE, KEYS |
| `memory.py` | 메모리 사용량 계산, LRU 제거 |
| `ttl.py` | EXPIRE, TTL |
| `errors.py` | 오류 문자열 |
| `hashmap.py` | 체이닝 해시맵, 리사이징 |
| `doubly_linked_list.py` | LRU 사용 순서 |
| `min_heap.py` | TTL 만료 시각 정렬 |

## 간단한 구현 방식

- 해시맵의 해시는 문자 코드 합계를 사용하므로 교육용이며 충돌이 많을 수 있습니다.
- 메모리 사용량은 키와 값의 UTF-8 바이트 길이만 합산합니다. Python 객체 자체의 메모리 크기는 계산하지 않습니다.
- TTL은 명령어를 실행할 때 만료된 키를 정리합니다. 백그라운드 스레드는 없습니다.
- 복잡한 Redis 기능 없이 기본 데이터 구조 연습에 초점을 맞췄습니다.
