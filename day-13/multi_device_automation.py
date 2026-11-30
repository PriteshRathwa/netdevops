from datetime import datetime
from pathlib import Path
import logging

from netmiko import ConnectHandler
from inventory import ROUTERS


# Project directories
BASE_DIR = Path(__file__).resolve().parent
BACKUP_DIR = BASE_DIR / "backups"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"

for directory in (BACKUP_DIR, REPORT_DIR, LOG_DIR):
    directory.mkdir(parents=True, exist_ok=True)


# Timestamp for this execution
TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_DIR / f"automation_{TIMESTAMP}.log"
        ),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


def connect_to_router(router_name, router):
    """Establish an SSH connection to a router."""

    logger.info("Connecting to %s", router_name)

    connection = ConnectHandler(**router)

    logger.info(
        "Connected to %s successfully",
        router_name,
    )

    return connection


def execute_command(connection, command):
    """Execute an FRR command through vtysh."""

    return connection.send_command(
        f'vtysh -c "{command}"'
    )


def save_output(file_path, output):
    """Save command output to a text file."""

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8") as file:
        file.write(output)
        file.write("\n")


def collect_router_data(router_name, router):
    """Collect configuration and operational data."""

    connection = None

    try:
        connection = connect_to_router(
            router_name,
            router,
        )

        # Retrieve running configuration
        logger.info(
            "Collecting running configuration from %s",
            router_name,
        )

        running_config = execute_command(
            connection,
            "show running-config",
        )

        config_file = (
            BACKUP_DIR
            / router_name
            / f"running_config_{TIMESTAMP}.txt"
        )

        save_output(config_file, running_config)

        logger.info(
            "Configuration backup saved: %s",
            config_file,
        )

        # Retrieve routing table
        logger.info(
            "Collecting routing table from %s",
            router_name,
        )

        routing_table = execute_command(
            connection,
            "show ip route",
        )

        # Retrieve interface information
        logger.info(
            "Collecting interface information from %s",
            router_name,
        )

        interfaces = execute_command(
            connection,
            "show interface brief",
        )

        # Generate a combined report
        report = (
            f"Router: {router_name}\n"
            f"Timestamp: {TIMESTAMP}\n"
            f"\n{'=' * 60}\n"
            f"RUNNING CONFIGURATION\n"
            f"{'=' * 60}\n"
            f"{running_config}\n"
            f"\n{'=' * 60}\n"
            f"ROUTING TABLE\n"
            f"{'=' * 60}\n"
            f"{routing_table}\n"
            f"\n{'=' * 60}\n"
            f"INTERFACE INFORMATION\n"
            f"{'=' * 60}\n"
            f"{interfaces}\n"
        )

        report_file = (
            REPORT_DIR
            / f"{router_name}_report_{TIMESTAMP}.txt"
        )

        save_output(report_file, report)

        logger.info(
            "Report generated: %s",
            report_file,
        )

        return True

    except Exception:
        logger.exception(
            "Automation failed for %s",
            router_name,
        )

        return False

    finally:
        if connection is not None:
            connection.disconnect()

            logger.info(
                "Disconnected from %s",
                router_name,
            )


def main():
    """Run automation against all routers."""

    logger.info("Starting multi-device automation")

    successful = 0
    failed = 0

    for router_name, router in ROUTERS.items():
        if collect_router_data(router_name, router):
            successful += 1
        else:
            failed += 1

    logger.info(
        "Automation completed | Successful: %s | Failed: %s",
        successful,
        failed,
    )


if __name__ == "__main__":
    main()
