import json
import logging
from datetime import datetime
from pathlib import Path

from netmiko import ConnectHandler

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

# Router inventory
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

OUTPUT_DIR = Path("output")


def parse_interfaces(output):
    """Convert FRR interface brief output into structured data."""
    interfaces = {}

    for line in output.splitlines():
        parts = line.split()

        if not parts:
            continue

        # Skip the table header and separator lines.
        if parts[0] in ("Interface", "---------"):
            continue

        # Interface rows contain name, status, VRF, and optional address.
        if len(parts) >= 3 and parts[1] in ("up", "down"):
            name = parts[0]

            interfaces[name] = {
                "is_up": parts[1] == "up",
                "vrf": parts[2],
                "addresses": [],
            }

            # Some interface addresses appear on the same line.
            if len(parts) >= 4:
                interfaces[name]["addresses"].append(parts[3])

        # Continuation lines contain additional addresses.
        elif line.startswith(" ") and interfaces:
            address = parts[-1]

            if "/" in address:
                last_interface = list(interfaces)[-1]
                interfaces[last_interface]["addresses"].append(
                    address.lstrip("+")
                )

    return interfaces

def collect_router_facts(router_name, device):
    """Collect basic facts from an FRR router."""
    logging.info("Connecting to %s (%s)", router_name, device["host"])

    try:
        with ConnectHandler(**device) as connection:
            facts = {
                "hostname": router_name,
                "management_ip": device["host"],
                "collected_at": datetime.now().isoformat(
                    timespec="seconds"
                ),
                "version": connection.send_command(
                    "vtysh -c 'show version'"
                ),
                "interfaces": parse_interfaces(connection.send_command(
                    "vtysh -c 'show interface brief'")
                ),
            }

            return facts

    except Exception:
        logging.exception("Failed to collect facts from %s", router_name)
        return None


def save_facts(router_name, facts):
    """Save router facts as a JSON file."""
    if not facts:
        return

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / f"{router_name.lower()}_facts.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(facts, file, indent=4)

    logging.info("Saved facts for %s to %s", router_name, output_file)

def validate_interfaces(router_name, facts):
    """Validate the router's management interface."""
    interfaces = facts.get("interfaces", {})

    management_interface = interfaces.get("eth0")

    if not management_interface:
        logging.error("%s: eth0 not found", router_name)
        return False

    if not management_interface["is_up"]:
        logging.error("%s: eth0 is DOWN", router_name)
        return False

    expected_ip = facts["management_ip"]

    if not any(
        address.startswith(expected_ip + "/")
        for address in management_interface["addresses"]
    ):
        logging.error(
            "%s: expected management IP %s not found on eth0",
            router_name,
            expected_ip,
        )
        return False

    logging.info(
        "%s: eth0 is UP and management IP is correct",
        router_name,
    )
    return True

def main():
    for router_name, device in ROUTERS.items():
        facts = collect_router_facts(router_name, device)

        if facts:
            validate_interfaces(router_name, facts)
            save_facts(router_name, facts)

    logging.info("Day 12 facts collection completed")


if __name__ == "__main__":
    main()
