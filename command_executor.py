"""
This module executes the validated commands.
"""

import subprocess
import shlex


def execute_command(command, machine=None):
    """
    Executes a single validated command.

    Args:
        command (dict): A dictionary representing a command, with "cmd" and "args" keys.
        machine (dict | None): Execution target. Defaults to local execution.

    Returns:
        tuple: A tuple containing the stdout, stderr, and return code of the command.
    """
    cmd = command.get("cmd")
    args = command.get("args", [])
    machine = machine or {"type": "local"}

    if machine.get("type") == "ssh":
        target = machine["host"]
        if machine.get("user"):
            target = f'{machine["user"]}@{target}'

        ssh_command = [
            "ssh",
            "-o",
            "BatchMode=yes",
            "-o",
            "StrictHostKeyChecking=accept-new",
            "-o",
            "ConnectTimeout=10",
            "-p",
            str(machine.get("port", 22)),
            target,
            shlex.join([cmd] + args),
        ]
    else:
        ssh_command = [cmd] + args

    try:
        result = subprocess.run(
            ssh_command,
            capture_output=True,
            text=True,
            shell=False,
            timeout=10,  # 10-second timeout
            check=False,
        )
        return result.stdout, result.stderr, result.returncode
    except FileNotFoundError:
        missing_command = "ssh" if machine.get("type") == "ssh" else cmd
        return "", f"Command not found: {missing_command}", 1
    except subprocess.TimeoutExpired:
        return "", f"Command timed out: {cmd}", 1
    except Exception as e:
        return "", f"An error occurred: {e}", 1
