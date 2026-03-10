from safe_commands import SAFE_COMMANDS

def validate_command(command):
    cmd = command.get("cmd")
    args = command.get("args", [])

    if cmd not in SAFE_COMMANDS:
        return False

    allowed_flags = SAFE_COMMANDS[cmd]

    for arg in args:
        if arg.startswith("-"):
            if not any(arg.startswith(flag) for flag in allowed_flags):
                return False
        # paths, filenames, numbers are allowed

    return True
