SAFE_COMMANDS = {
    
    # Logs & inspection
    "journalctl": ["-u", "--since", "--until", "-n", "--no-pager"],

    # File & Disk
    "ls": ["-l", "-h", "-a"],
    "df": ["-h", "-T"],
    "du": ["-s", "-h"],
    "stat": [],
    "find": ["-type", "-name"],

    # File viewing
    "cat": [],
    "less": [],
    "head": ["-n"],
    "tail": ["-n"],
    "wc": ["-l", "-w", "-c"],
    "file": [],
    "grep": ["-i", "-n", "-w", "--color=never"],

    # Memory & CPU
    "free": ["-m", "-g", "-h"],
    "vmstat": [],
    "iostat": [],
    "mpstat": [],
    "uptime": [],

    # Process & user
    "ps": ["aux"],
    "top": ["-b", "-n"],
    "whoami": [],
    "id": [],
    "who": [],

    # OS & system
    "uname": ["-a"],
    "hostname": [],
    "arch": [],
    "lsb_release": ["-a"],

    # Network (read-only)
    "ip": ["a", "addr", "link"],
    "ss": ["-tuln"],
    "netstat": ["-tuln"],
    "ping": ["-c"],
    "traceroute": [],

    # Hardware
    "lsblk": ["-f"],
    "mount": [],
}