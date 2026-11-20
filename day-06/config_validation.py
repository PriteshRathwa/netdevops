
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
        "interfaces": {
            "eth1": "192.168.1.1/24",
            "eth2": "10.0.12.1/30",
        },
        "route": "ip route 192.168.2.0/24 10.0.12.2",
    },
    "R2": {
        "device_type": "linux",
        "host": "172.20.20.5",
        "username": "root",
        "use_keys": True,
        "key_file": "/home/blaze/.ssh/netdevops-lab",
        "conn_timeout": 10,
        "interfaces": {
            "eth1": "10.0.12.2/30",
            "eth2": "192.168.2.1/24",
        },
        "route": "ip route 192.168.1.0/24 10.0.12.1",
    },
}


def check_interface(config, interface, expected_ip):
    lines = [line.strip() for line in config.splitlines()]

    try:
        start = lines.index(f"interface {interface}")
    except ValueError:
        return False

    for line in lines[start + 1:]:
        if line in ("exit", "!"):
            break

        if line == f"ip address {expected_ip}":
            return True

    return False


timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
report_dir = Path("reports")
report_dir.mkdir(parents=True, exist_ok=True)

report = []
overall_pass = True

for name, device in routers.items():
    connection = None

    print(f"\nConnecting to {name}...")
    report.append(f"\n===== {name} =====")

    try:
        connection = ConnectHandler(**{
            key: value for key, value in device.items()
            if key not in ("interfaces", "route")
        })

        print(f"Connected to {name} successfully!")

        config = connection.send_command(
            "vtysh -c 'show running-config'"
        )

        # Validate interface IP addresses
        for interface, expected_ip in device["interfaces"].items():
            passed = check_interface(config, interface, expected_ip)

            status = "PASS" if passed else "FAIL"
            message = (
                f"{status}: {interface} expected IP {expected_ip}"
            )

            print(message)
            report.append(message)

            if not passed:
                overall_pass = False

        # Validate static route
        lines = [line.strip() for line in config.splitlines()]
        passed = device["route"] in lines

        status = "PASS" if passed else "FAIL"
        message = f"{status}: {device['route']}"

        print(message)
        report.append(message)

        if not passed:
            overall_pass = False

    except Exception as error:
        message = f"ERROR: {name} - {error}"
        print(message)
        report.append(message)
        overall_pass = False

    finally:
        if connection:
            connection.disconnect()
            print(f"Disconnected from {name}")

# Overall result
result = "PASS" if overall_pass else "FAIL"

print(f"\nOverall Validation: {result}")
report.append(f"\nOverall Validation: {result}")

# Save validation report
report_file = report_dir / f"validation_{timestamp}.txt"
report_file.write_text("\n".join(report) + "\n")

print(f"Report saved: {report_file}")
