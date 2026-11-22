
import logging
from pathlib import Path
from datetime import datetime
from netmiko import ConnectHandler
from datetime import datetime


# Create log directory
LOG_DIR = Path("logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Generate timestamped log filename
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
log_file = LOG_DIR / f"network_automation_{timestamp}.log"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

logger.info("Network automation toolkit started")
logger.info("Logging initialized successfully")


# Router inventory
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



def connect_to_router(router_name, device):
    """Establish an SSH connection to a network device."""

    try:
        logger.info("Connecting to %s (%s)...", router_name, device["host"])

        connection = ConnectHandler(**device)

        logger.info("Successfully connected to %s", router_name)
        return connection

    except Exception:
        logger.exception("Failed to connect to %s", router_name)
        return None



def execute_command(connection, router_name, command):
    """Execute a command on a connected network device."""

    try:
        logger.info("%s: Executing command: %s", router_name, command)

        output = connection.send_command(command)

        logger.info("%s: Command executed successfully", router_name)
        return output

    except Exception:
        logger.exception("%s: Command execution failed", router_name)
        return None





# Automated running configuration backups
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

for name, device in routers.items():
    connection = connect_to_router(name, device)

    if connection:
        try:
            output = execute_command(
                connection,
                name,
                "vtysh -c 'show running-config'"
            )

            if output:
                backup_dir = Path("backups") / name
                backup_dir.mkdir(parents=True, exist_ok=True)

                backup_file = backup_dir / f"running_config_{timestamp}.cfg"
                backup_file.write_text(output + "\n")

                logger.info(
                    "%s: Configuration backup saved to %s",
                    name,
                    backup_file
                )

        finally:
            connection.disconnect()
            logger.info("Disconnected from %s", name)
