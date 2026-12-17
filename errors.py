"""명령어 오류 메시지를 모아 둔다."""

INTEGER_ERROR: str = "(error) ERR value is not an integer or out of range"
OOM_ERROR: str = "(error) OOM command not allowed when used_memory > 'maxmemory'"


def unknown_command(command: str) -> str:
    return "(error) ERR unknown command '" + command + "'"


def wrong_number_of_arguments(command: str) -> str:
    name: str = command.lower()
    return "(error) ERR wrong number of arguments for '" + name + "' command"
