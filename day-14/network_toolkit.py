import logging
from netmiko import ConnectHandler
from datetime import datetime
from inventory import ROUTERS, BACKUP_DIR, REPORT_DIR
import difflib


logger = logging.getLogger(__name__)


def connect_router(router_name):
    """Establish an SSH connection to a router."""

    if router_name not in ROUTERS:
        raise ValueError(f"Unknown router: {router_name}")

    device = ROUTERS[router_name].copy()

    logger.info(
        "Connecting to %s (%s)",
        router_name,
        device["host"],
    )

    connection = ConnectHandler(**device)

    logger.info("Connected to %s", router_name)

    return connection


def execute_command(router_name, command):
    """Execute a command and return its output."""

    connection = None

    try:
        connection = connect_router(router_name)

        output = connection.send_command(command)

        logger.info(
            "Command executed successfully on %s",
            router_name,
        )

        return output

    except Exception:
        logger.exception(
            "Command execution failed on %s",
            router_name,
        )
        raise

    finally:
        if connection:
            connection.disconnect()
            logger.info("Disconnected from %s", router_name)

def backup_configuration(router_name):
    """Save a timestamped running configuration backup."""

    connection = None

    try:
        connection = connect_router(router_name)

        config = connection.send_command(
            "vtysh -c 'show running-config'"
        )

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        router_backup_dir = BACKUP_DIR / router_name
        router_backup_dir.mkdir(parents=True, exist_ok=True)

        backup_file = (
            router_backup_dir
            / f"running_config_{timestamp}.txt"
        )

        backup_file.write_text(config, encoding="utf-8")

        if backup_file.stat().st_size == 0:
            raise ValueError("Backup file is empty")

        logger.info(
            "Configuration backup saved for %s: %s",
            router_name,
            backup_file,
        )

        return backup_file

    except Exception:
        logger.exception(
            "Configuration backup failed for %s",
            router_name,
        )
        raise

    finally:
        if connection:
            connection.disconnect()


def compare_configurations(router_name):
    """Compare the latest two configuration backups."""

    router_backup_dir = BACKUP_DIR / router_name

    backups = sorted(
        router_backup_dir.glob("running_config_*.txt"),
        reverse=True,
    )

    if len(backups) < 2:
        logger.warning(
            "Not enough backups available for %s",
            router_name,
        )
        return None

    latest_backup = backups[0]
    previous_backup = backups[1]

    latest_config = latest_backup.read_text(
        encoding="utf-8"
    ).splitlines()

    previous_config = previous_backup.read_text(
        encoding="utf-8"
    ).splitlines()

    diff = list(
        difflib.unified_diff(
            previous_config,
            latest_config,
            fromfile=str(previous_backup),
            tofile=str(latest_backup),
            lineterm="",
        )
    )

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report_file = (
        REPORT_DIR
        / f"{router_name}_config_diff_{timestamp}.txt"
    )

    report_file.write_text(
        "\n".join(diff) + "\n",
        encoding="utf-8",
    )

    logger.info(
        "Configuration comparison saved for %s: %s",
        router_name,
        report_file,
    )

    return report_file
