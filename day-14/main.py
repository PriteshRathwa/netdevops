import json
import logging

from inventory import ROUTERS, REPORT_DIR, LOG_DIR
from network_toolkit import (
    execute_command,
    backup_configuration,
    compare_configurations,
)

# Configure logging
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "automation.log"),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


def collect_network_data(router_name):
    """Collect and save structured network data."""

    data = {
        "router": router_name,
        "interfaces": execute_command(
            router_name,
            "vtysh -c 'show interface brief'",
        ).splitlines(),
        "routing_table": execute_command(
            router_name,
            "vtysh -c 'show ip route'",
        ).splitlines(),
    }

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = REPORT_DIR / f"{router_name}_network_data.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    logger.info("Network data saved for %s", router_name)


def main():
    logger.info("Day 14 automation started")

    for router_name in ROUTERS:
        logger.info("Processing %s", router_name)

        try:
            collect_network_data(router_name)

            backup_configuration(router_name)

            compare_configurations(router_name)

        except Exception:
            logger.exception(
                "Automation failed for %s",
                router_name,
            )

    logger.info("Day 14 automation completed")


if __name__ == "__main__":
    main()
