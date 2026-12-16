"""Mini Redis 실행 진입점.

사용자 입력을 받아 명령어와 인자로 분리하고, MiniRedis에 실행을 위임한다.
종료 명령(exit/quit) 전까지 REPL을 반복하는 부분은 직접 구현한다.
"""

from mini_redis import MiniRedis


def parse_command(line):
    """한 줄의 입력을 명령어와 인자 목록으로 변환한다.

    따옴표로 감싼 값을 하나의 인자로 취급하도록 구현한다.
    """
    raise NotImplementedError


def main():
    """mini-redis> 프롬프트에서 입력, 실행, 결과 출력을 반복한다."""
    redis = MiniRedis()
    raise NotImplementedError


if __name__ == "__main__":
    main()
