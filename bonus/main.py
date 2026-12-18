"""보너스 CLI. 기존 파싱 함수와 명령 처리 로직을 재사용한다."""

from main import parse_command
from bonus.extended_redis import ExtendedMiniRedis


def main() -> None:
    redis = ExtendedMiniRedis()
    print("Mini Redis Bonus 시작! 종료: exit 또는 quit")
    while True:
        try:
            command, args = parse_command(input("mini-redis-bonus> "))
        except (EOFError, KeyboardInterrupt):
            print()
            break
        except ValueError:
            print("(error) ERR invalid quoted string")
            continue
        if command in ("EXIT", "QUIT"):
            break
        if command:
            print(redis.execute(command, args))


if __name__ == "__main__":
    main()
