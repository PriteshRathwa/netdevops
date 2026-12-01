from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

ROUTERS = {
    "R1": {
        "device_type": "linux",
        "host": "172.20.20.4",
        "username": "root",
        "use_keys": True,
        "key_file": "/home/blaze/.ssh/netdevops-lab",
    },
    "R2": {
        "device_type": "linux",
        "host": "172.20.20.5",
        "username": "root",
        "use_keys": True,
        "key_file": "/home/blaze/.ssh/netdevops-lab",
    },
}

BACKUP_DIR = BASE_DIR / "backups"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"