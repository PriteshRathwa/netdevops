import logging
from pathlib import Path
from datetime import datetime
from difflib import unified_diff

from netmiko import ConnectHandler


# -----------------------------
# Directories
# -----------------------------

BACKUP_DIR = Path("backups")
REPORT_DIR = Path("reports")
LOG_DIR = Path("logs")

REPORT_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)


# -----------------------------
# Logging
# -----------------------------

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
log_file = LOG_DIR / f"config_comparison_{timestamp}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


# -----------------------------
# Router inventory
# -----------------------------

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


# -----------------------------
# Find latest backup
# -----------------------------

def get_latest_backup(router_name):
    """Find the latest timestamped configuration backup."""

    router_backup_dir = BACKUP_DIR / router_name

    backup_files = list(
        router_backup_dir.glob("running_config_*.cfg")
    )

    if not backup_files:
        raise FileNotFoundError(
            f"No configuration backups found for {router_name}"
        )

    # Backup filenames contain timestamps, so sort by filename.
    latest_backup = max(
        backup_files,
        key=lambda file: file.name,
    )

    logger.info(
        "%s | Latest backup: %s",
        router_name,
        latest_backup,
    )

    return latest_backup


# -----------------------------
# Normalize configuration
# -----------------------------

def normalize_config(config):
    """Remove generated headers and insignificant blank lines."""

    ignored_lines = {
        "Building configuration...",
        "Current configuration:",
    }

    normalized_lines = []

    for line in config.splitlines():
        line = line.strip()

        if not line:
            continue

        if line in ignored_lines:
            continue

        normalized_lines.append(line)

    return normalized_lines


# -----------------------------
# Retrieve running config
# -----------------------------

def get_running_config(router_name, device):
    """Connect to a router and retrieve its running configuration."""

    connection = None

    try:
        logger.info(
            "%s | Connecting to %s",
            router_name,
            device["host"],
        )

        connection = ConnectHandler(**device)

        logger.info("%s | Connected successfully", router_name)

        output = connection.send_command(
            "vtysh -c 'show running-config'",
            read_timeout=60,
        )

        if not output.strip():
            raise RuntimeError(
                f"{router_name}: Running configuration is empty"
            )

        logger.info(
            "%s | Running configuration retrieved",
            router_name,
        )

        return output

    except Exception:
        logger.exception(
            "%s | Failed to retrieve running configuration",
            router_name,
        )
        raise

    finally:
        if connection:
            connection.disconnect()

            logger.info(
                "%s | Disconnected",
                router_name,
            )


# -----------------------------
# Compare configurations
# -----------------------------

def compare_configs(router_name, backup_file, current_config):
    """Compare the saved backup with the current configuration."""

    previous_config = normalize_config(
        backup_file.read_text(encoding="utf-8")
    )

    current_lines = normalize_config(current_config)

    differences = list(
        unified_diff(
            previous_config,
            current_lines,
            fromfile=f"{router_name}_previous",
            tofile=f"{router_name}_current",
            lineterm="",
        )
    )

    if not differences:
        logger.info(
            "%s | No configuration changes detected",
            router_name,
        )

        return (
            f"{router_name}: No configuration changes detected.\n"
        )

    logger.warning(
        "%s | Configuration changes detected",
        router_name,
    )

    return "\n".join(differences) + "\n"


# -----------------------------
# Save comparison report
# -----------------------------

def save_report(router_name, comparison):
    """Save a timestamped comparison report."""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_file = REPORT_DIR / (
        f"{router_name}_comparison_{timestamp}.txt"
    )

    report_file.write_text(
        comparison,
        encoding="utf-8",
    )

    logger.info(
        "%s | Report saved to %s",
        router_name,
        report_file,
    )


# -----------------------------
# Main workflow
# -----------------------------

def main():
    logger.info("Configuration comparison started")

    results = {}

    for router_name, device in routers.items():
        print(f"\nComparing configuration for {router_name}...")

        try:
            backup_file = get_latest_backup(router_name)

            current_config = get_running_config(
                router_name,
                device,
            )

            comparison = compare_configs(
                router_name,
                backup_file,
                current_config,
            )

            print(comparison)

            save_report(router_name, comparison)

            results[router_name] = True

        except Exception:
            logger.exception(
                "%s | Configuration comparison failed",
                router_name,
            )

            print(
                f"ERROR: Configuration comparison failed for {router_name}"
            )

            results[router_name] = False

    successful = [
        name for name, ok in results.items() if ok
    ]

    failed = [
        name for name, ok in results.items() if not ok
    ]

    logger.info(
        "Comparison summary: %d successful, %d failed",
        len(successful),
        len(failed),
    )

    if failed:
        logger.error(
            "Comparison failed for: %s",
            ", ".join(failed),
        )
    else:
        logger.info(
            "All router comparisons completed successfully"
        )


if __name__ == "__main__":
    main()
