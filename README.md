# Mini Redis

Python 3.8+ 기반 CLI Mini Redis 학습 프로젝트입니다.

현재는 파일 구조만 구성된 상태이며, 기능은 아직 구현되지 않았습니다.

## 구성

- `main.py`: CLI REPL 및 명령어 파싱
- `mini_redis.py`: 데이터 구조와 명령어 실행 조율
- `string_commands.py`: SET, GET, DEL, EXISTS, DBSIZE, KEYS
- `memory.py`: maxmemory, used_memory, evicted_keys 및 LRU 제거
- `ttl.py`: EXPIRE, TTL 및 만료 확인
- `errors.py`: Redis 스타일 에러 메시지
- `hashmap.py`: 체이닝 방식 해시맵
- `doubly_linked_list.py`: LRU를 위한 이중 연결 리스트
- `min_heap.py`: TTL 만료 시간을 위한 최소 힙

## 실행(기능 구현 후)

```bash
python main.py
```
