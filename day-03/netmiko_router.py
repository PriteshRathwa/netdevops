
from netmiko import ConnectHandler

router = {
    "device_type": "linux",
    "host": "172.20.20.4",
    "username": "root",
    "use_keys": True,
    "key_file": "/home/blaze/.ssh/netdevops-lab",
    "conn_timeout": 10,
}

try:
    print("Connecting to R1...")

    connection = ConnectHandler(**router)

    print("SSH connection successful!")

    commands = [
        "vtysh -c 'show ip route'",
        "vtysh -c 'show interface brief'"
    ]

    for command in commands:
        print(f"\nExecuting: {command}")
        output = connection.send_command(command)
        print(output)

    connection.disconnect()
    print("\nDisconnected from R1.")

except Exception as error:
    print(f"Automation failed: {error}")
