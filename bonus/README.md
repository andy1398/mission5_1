# Mini Redis 보너스

기본 파일은 수정하지 않고 별도 패키지에서 확장한다.

## 실행

저장소 루트에서:

```bash
python -m bonus.main
python -m unittest discover -s tests -v
```

기존 `python main.py`는 그대로 동작한다.

## 구현 내용

- DynamicArray: ctypes 고정 배열을 두 배로 확장, 인덱싱·삽입·삭제. append 분할상환 O(1), 중간 삽입/삭제 O(n).
- BinaryTree: 레벨 순서 삽입, 전위·중위·후위·레벨 순회 O(n).
- BinarySearchTree: 정수 삽입/탐색/삭제 O(h), 중복 무시. 균형 트리가 아니므로 최악 O(n).
- 스택/큐/덱: 별도 문서 참조.
- PubSub: 기존 HashMap과 신규 DynamicArray를 합성하여 채널 및 수신함 관리.

## Pub/Sub 예제

```text
SUBSCRIBE news alice
(integer) 1
SUBSCRIBE news bob
(integer) 2
PUBLISH news "hello world"
(integer) 2
READ alice
1) "news" "hello world"
UNSUBSCRIBE news alice
(integer) 1
PUBLISH news again
(integer) 1
READ bob
1) "news" "hello world"
2) "news" "again"
```

구독자 이름을 명시하는 단일 프로세스 CLI 학습용 모델이다. READ는 대기 메시지를 소비한다. 구독 해제 이후에는 새로운 메시지가 전달되지 않으며 이전 수신 메시지는 남는다. 미구독자에게 과거 메시지를 재생하지 않는다. 실제 Redis의 네트워크 연결, 실시간 push, RESP, 메모리 제한에 대한 Pub/Sub 사용량 통합은 구현하지 않는다.
