"""
Load available execution targets for the UI.
"""

import json
from pathlib import Path


MACHINES_FILE = Path(__file__).with_name("machines.json")


def load_machines():
    """
    Return configured machines with a guaranteed local fallback.
    """
    machines = [
        {
            "id": "local",
            "label": "Local machine",
            "type": "local",
            "host": "",
            "user": "",
            "port": 22,
        }
    ]

    if not MACHINES_FILE.exists():
        return machines

    try:
        with MACHINES_FILE.open("r", encoding="utf-8") as file:
            configured = json.load(file)
    except (OSError, json.JSONDecodeError):
        return machines

    if not isinstance(configured, list):
        return machines

    for item in configured:
        if not isinstance(item, dict):
            continue

        machine_id = str(item.get("id", "")).strip()
        label = str(item.get("label", machine_id)).strip()
        machine_type = str(item.get("type", "ssh")).strip().lower()
        host = str(item.get("host", "")).strip()
        user = str(item.get("user", "")).strip()
        try:
            port = int(item.get("port", 22))
        except (TypeError, ValueError):
            port = 22

        if not machine_id or machine_type not in {"local", "ssh"}:
            continue

        if machine_type == "ssh" and not host:
            continue

        machines.append(
            {
                "id": machine_id,
                "label": label or machine_id,
                "type": machine_type,
                "host": host,
                "user": user,
                "port": port,
            }
        )

    return machines
