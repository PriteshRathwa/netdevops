import logging
import paramiko

from pathlib import Path
from datetime import datetime


# Directory configuration
BACKUP_DIR = Path("backups")
LOG_DIR = Path("logs")

BACKUP_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)


# Logging configuration
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

log_file = LOG_DIR / f"paramiko_{timestamp}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


# Router inventory
routers = {
    "R1": {
        "host": "172.20.20.4",
        "username": "root",
        "key_filename": "/home/blaze/.ssh/netdevops-lab",
    },
    "R2": {
        "host": "172.20.20.5",
        "username": "root",
        "key_filename": "/home/blaze/.ssh/netdevops-lab",
    },
}


def connect_to_router(router_name, device):
    """Establish an SSH connection to a router."""

    client = paramiko.SSHClient()

    # Use previously trusted SSH host keys.
    client.load_system_host_keys()

    # Automatically trust unknown host keys in this lab.
    # Production environments should verify host keys.
    client.set_missing_host_key_policy(
        paramiko.AutoAddPolicy()
    )

    try:
        logger.info(
            "Connecting to %s (%s)",
            router_name,
            device["host"],
        )

        client.connect(
            hostname=device["host"],
            username=device["username"],
            key_filename=device["key_filename"],
            timeout=10,
            banner_timeout=10,
            auth_timeout=10,
        )

        logger.info(
            "Connected to %s successfully",
            router_name,
        )

        return client

    except Exception:
        logger.exception(
            "%s: SSH connection failed",
            router_name,
        )

        client.close()
        return None


def execute_command(client, command):
    """Execute a command and return its output."""

    stdin, stdout, stderr = client.exec_command(
        command,
        timeout=30,
    )

    output = stdout.read().decode(
        "utf-8",
        errors="replace",
    )

    error = stderr.read().decode(
        "utf-8",
        errors="replace",
    )

    exit_status = stdout.channel.recv_exit_status()

    if exit_status != 0:
        raise RuntimeError(
            f"Command failed: {error.strip()}"
        )

    return output


def backup_configuration(router_name, device):
    """Retrieve and save a router's running configuration."""

    client = None

    try:
        client = connect_to_router(
            router_name,
            device,
        )

        if client is None:
            return False

        logger.info(
            "%s: Retrieving running configuration",
            router_name,
        )

        output = execute_command(
            client,
            "vtysh -c 'show running-config'",
        )

        if not output.strip():
            logger.error(
                "%s: Running configuration is empty",
                router_name,
            )
            return False

        router_backup_dir = BACKUP_DIR / router_name

        router_backup_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        backup_file = router_backup_dir / (
            f"running_config_{timestamp}.cfg"
        )

        backup_file.write_text(
            output + "\n",
            encoding="utf-8",
        )

        if (
            backup_file.is_file()
            and backup_file.stat().st_size > 0
        ):
            logger.info(
                "%s: Backup saved to %s",
                router_name,
                backup_file,
            )
            return True

        logger.error(
            "%s: Backup verification failed",
            router_name,
        )

        return False

    except Exception:
        logger.exception(
            "%s: Backup failed",
            router_name,
        )
        return False

    finally:
        if client is not None:
            client.close()

            logger.info(
                "Disconnected from %s",
                router_name,
            )


def main():
    logger.info("Paramiko automation started")

    results = {}

    for router_name, device in routers.items():
        results[router_name] = backup_configuration(
            router_name,
            device,
        )

    successful = [
        name
        for name, ok in results.items()
        if ok
    ]

    failed = [
        name
        for name, ok in results.items()
        if not ok
    ]

    logger.info(
        "Backup summary: %d successful, %d failed",
        len(successful),
        len(failed),
    )

    if failed:
        logger.error(
            "Backup failed for: %s",
            ", ".join(failed),
        )
    else:
        logger.info(
            "All router backups completed successfully"
        )


if __name__ == "__main__":
    main()