# 스택·큐·덱

| 자료구조 | 규칙 | 삽입 | 제거 | 대표 용도 |
| --- | --- | --- | --- | --- |
| 스택 | LIFO (후입선출) | top | top | 함수 호출, 실행 취소, DFS |
| 큐 | FIFO (선입선출) | rear | front | 작업 대기열, BFS |
| 덱 | 양쪽 끝 사용 | front/rear | front/rear | 슬라이딩 윈도우, LRU |

예: A, B, C 순서로 삽입했을 때 스택은 C, B, A, 큐는 A, B, C 순서로 제거한다. 덱은 양 끝 중 원하는 쪽에서 제거한다.

## 기존 코드와 연결

기존 `doubly_linked_list.DoublyLinkedList`의 연산을 재사용하면 세 자료구조의 끝 연산을 구현할 수 있다.

- 스택: insert_front / remove_front
- 큐: insert_back / remove_front
- 덱: insert_front / insert_back / remove_front / remove_back

연결 리스트의 양 끝 삽입·제거는 O(1), 전체 공간은 O(n)이다. 배열 기반 스택의 append는 분할상환 O(1), 중간 삽입과 앞쪽 제거는 O(n)이다. 배열 기반 큐에서 앞쪽 이동을 피하려면 원형 버퍼를 사용할 수 있다.

Mini Redis의 LRU는 최근 사용 키를 head로 이동하고 tail에서 오래된 키를 제거한다. 해시맵이 노드 참조를 보관하므로 해당 노드 이동은 O(1)이다. 보너스 이진 트리의 레벨 순회는 동적 배열에 읽기 인덱스를 두어 큐처럼 사용한다.
