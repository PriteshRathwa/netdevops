
from netmiko import ConnectHandler
import logging
from pathlib import Path
from datetime import datetime
import shlex

# Logging configuration
LOG_DIR = Path("logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
log_file = LOG_DIR / f"config_deploy_{timestamp}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

logger.info("Network configuration deployment started")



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



# Configuration commands for each router
config_commands = {
    "R1": [
        "interface eth1",
        "description Managed by NetDevOps Day 8",
        "exit",
        "interface eth2",
        "description Managed by NetDevOps Day 8",
        "exit",
    ],
    "R2": [
        "interface eth1",
        "description Managed by NetDevOps Day 8",
        "exit",
        "interface eth2",
        "description Managed by NetDevOps Day 8",
        "exit",
    ],
}

logger.info("Configuration commands prepared for all routers")





def deploy_configuration(router_name, device, commands):
    """Deploy FRR configuration in one vtysh session."""

    connection = None

    try:
        logger.info("Connecting to %s...", router_name)

        connection = ConnectHandler(**device)
        logger.info("Connected to %s", router_name)

        all_commands = [
            "configure terminal",
            *commands,
            "end"
        ]

        command_string = "vtysh " + " ".join(
            f"-c {shlex.quote(command)}"
            for command in all_commands
        )

        output = connection.send_command(command_string)

        print(f"\n===== {router_name} Deployment Output =====")
        print(output)

        if "% Unknown command" in output or "% Invalid" in output:
            logger.error("%s: Configuration rejected", router_name)
            return False

        logger.info("%s: Configuration commands submitted", router_name)
        return True

    except Exception:
        logger.exception("Deployment failed on %s", router_name)
        return False

    finally:
        if connection:
            connection.disconnect()
            logger.info("Disconnected from %s", router_name)




def verify_configuration(router_name, device):
    """Verify interface descriptions on a router."""

    connection = None
    expected = [
        "interface eth1",
        "description Managed by NetDevOps Day 8",
        "interface eth2",
        "description Managed by NetDevOps Day 8",
    ]

    try:
        logger.info("Verifying configuration on %s", router_name)

        connection = ConnectHandler(**device)

        output = connection.send_command(
            "vtysh -c 'show running-config'"
        )

        missing = [item for item in expected if item not in output]

        if missing:
            for item in missing:
                logger.error("%s: Missing configuration: %s", router_name, item)
            return False

        logger.info("%s: Configuration verification PASSED", router_name)
        return True

    except Exception:
        logger.exception("%s: Verification failed", router_name)
        return False

    finally:
        if connection:
            connection.disconnect()
            logger.info("Disconnected from %s after verification", router_name)



for router_name, device in routers.items():
    commands = config_commands[router_name]

    deployment_success = deploy_configuration(
        router_name, device, commands
    )

    if deployment_success:
        verification_success = verify_configuration(
            router_name, device
        )

        if verification_success:
            logger.info("%s: Deployment completed successfully", router_name)
        else:
            logger.error("%s: Deployment verification FAILED", router_name)
    else:
        logger.error("%s: Skipping verification due to deployment failure", router_name)

# Deploy configuration to all routers
"""for name, device in routers.items():
    commands = config_commands[name]

    success = deploy_configuration(name, device, commands)

    if success:
        logger.info("%s deployment completed successfully", name)
    else:
        logger.error("%s deployment failed", name)"""
