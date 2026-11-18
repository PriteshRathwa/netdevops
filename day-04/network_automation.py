
from netmiko import ConnectHandler
from datetime import datetime
from pathlib import Path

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

backup_root = Path("backups")
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

for name, device in routers.items():
    connection = None

    try:
        print(f"\nConnecting to {name}...")

        connection = ConnectHandler(**device)
        print(f"Connected to {name} successfully!")

        output = connection.send_command(
            "vtysh -c 'show ip route'"
        )

        backup_dir = backup_root / name
        backup_dir.mkdir(parents=True, exist_ok=True)

        backup_file = backup_dir / f"routing_table_{timestamp}.txt"
        backup_file.write_text(output)

        print(f"Routing table saved: {backup_file}")

    except Exception as error:
        print(f"Error on {name}: {error}")

    finally:
        if connection:
            connection.disconnect()
            print(f"Disconnected from {name}")
