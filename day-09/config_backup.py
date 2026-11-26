import logging
from pathlib import Path
from datetime import datetime
from netmiko import ConnectHandler

BACKUP_DIR = Path("backups")
LOG_DIR = Path("logs")

BACKUP_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
log_file = LOG_DIR / f"config_backup_{timestamp}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)
logger.info("Configuration backup started")


routers = {
    "R1": {
        "device_type": "linux",
        "host": "172.20.20.4",
        "username": "root",
        "use_keys": True,
        "key_file": "/home/blaze/.ssh/netdevops-lab",
        "conn_timeout": 10,
    },
    "R2": {
        "device_type": "linux",
        "host": "172.20.20.5",
        "username": "root",
        "use_keys": True,
        "key_file": "/home/blaze/.ssh/netdevops-lab",
        "conn_timeout": 10,
    },
}

logger.info("Router inventory loaded: %s", ", ".join(routers.keys()))


def backup_configuration(router_name, device):
    """Retrieve and save a router's running configuration."""
    connection = None

    try:
        logger.info("Connecting to %s (%s)...", router_name, device["host"])
        connection = ConnectHandler(**device)
        logger.info("Connected to %s successfully", router_name)

        output = connection.send_command(
            "vtysh -c 'show running-config'"
        )

        if not output.strip():
            logger.error("%s: Running configuration is empty", router_name)
            return False

        router_backup_dir = BACKUP_DIR / router_name
        router_backup_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = router_backup_dir / f"running_config_{timestamp}.cfg"
        backup_file.write_text(output + "\n", encoding="utf-8")

        if backup_file.is_file() and backup_file.stat().st_size > 0:
            logger.info("%s: Backup saved to %s", router_name, backup_file)
            return True

        logger.error("%s: Backup verification failed", router_name)
        return False

    except Exception:
        logger.exception("%s: Backup failed", router_name)
        return False

    finally:
        if connection:
            connection.disconnect()
            logger.info("Disconnected from %s", router_name)


results = {}

for router_name, device in routers.items():
    results[router_name] = backup_configuration(router_name, device)

successful = [name for name, ok in results.items() if ok]
failed = [name for name, ok in results.items() if not ok]

logger.info(
    "Backup summary: %d successful, %d failed",
    len(successful),
    len(failed),
)

if failed:
    logger.error("Backup failed for: %s", ", ".join(failed))
else:
    logger.info("All router backups completed successfully")
