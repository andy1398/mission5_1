"""터미널에서 명령어를 반복 입력하는 Mini Redis 실행 파일."""

import shlex
from mini_redis import MiniRedis


def parse_command(line):
    """공백으로 나누되 따옴표 안의 공백은 유지한다."""
    parts = shlex.split(line)
    if not parts:
        return "", []
    return parts[0].upper(), parts[1:]


def main():
    redis = MiniRedis()
    print("Mini Redis 시작! 종료: exit 또는 quit")
    while True:
        try:
            line = input("mini-redis> ")
            command, args = parse_command(line)
            if not command:
                continue
            if command in ("EXIT", "QUIT"):
                break
            print(redis.execute(command, args))
        except (EOFError, KeyboardInterrupt):
            print()
            break
        except ValueError:
            print("(error) 따옴표를 확인하세요.")


if __name__ == "__main__":
    main()
