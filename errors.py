"""Redis 스타일 오류 문자열을 중앙에서 관리한다.

명령어 처리기는 일관된 메시지를 반환하도록 아래 헬퍼를 사용한다.
"""

INTEGER_ERROR = "(error) ERR value is not an integer or out of range"
OOM_ERROR = "(error) OOM command not allowed when used_memory > 'maxmemory'"


def unknown_command(command):
    """존재하지 않는 명령어 오류 문자열을 생성한다."""
    raise NotImplementedError


def wrong_number_of_arguments(command):
    """인자 개수가 맞지 않을 때의 오류 문자열을 생성한다."""
    raise NotImplementedError
