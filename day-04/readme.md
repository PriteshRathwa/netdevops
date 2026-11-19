# Day 4 – Multi-Device Network Automation with Python and Netmiko

## Objective

Automate network device access using Python and Netmiko. Connect to multiple routers over SSH, retrieve routing tables, and save timestamped outputs as backups.

## Lab Environment

| Component | Details |
|---|---|
| Automation tool | Python 3.14.10 |
| Python library | Netmiko |
| Network emulator | Containerlab |
| Routing software | FRRouting (FRR) |
| SSH authentication | SSH key-based authentication |
| Routers | R1 and R2 |
| Host OS | Arch Linux |

## Network Topology

Reused the Day 3 Containerlab topology containing two FRRouting routers and two Alpine Linux hosts.

| Device | Management IP |
|---|---|
| R1 | 172.20.20.4 |
| R2 | 172.20.20.5 |

## Tasks Completed

1. Redeployed the Containerlab topology.
2. Configured SSH public-key authentication on R1 and R2.
3. Verified SSH connectivity to both routers.
4. Established SSH sessions using Netmiko.
5. Executed `show ip route` remotely through FRRouting.
6. Retrieved routing tables from both routers.
7. Saved timestamped routing-table backups.
8. Implemented exception handling and connection cleanup.

## Implementation

The Python automation script uses:

- `ConnectHandler` to establish SSH connections.
- A dictionary to store connection parameters for multiple routers.
- `send_command()` to execute FRRouting commands.
- `pathlib` to create backup directories and save files.
- `datetime` to generate timestamped filenames.
- `try/except/finally` for error handling and session cleanup.

## Project Structure

```text
day-04/
├── network_automation.py
├── backups/
│   ├── R1/
│   │   └── routing_table_<timestamp>.txt
│   └── R2/
│       └── routing_table_<timestamp>.txt
├── screenshots/
│   ├── topology.png
│   ├── containers.png
│   ├── ssh-connectivity.png
│   ├── automation-output.png
│   └── backup-files.png
└── README.md
```

## Verification

Successfully connected to both routers and generated the following backup files:

```text
backups/R1/routing_table_20261118_212541.txt
backups/R2/routing_table_20261118_212541.txt
```

The routing tables contain the expected connected and static routes.

- R1: Static route to `192.168.2.0/24` via `10.0.12.2`.
- R2: Static route to `192.168.1.0/24` via `10.0.12.1`.

## Screenshots

### 1. Containerlab Network Topology

![Containerlab topology](screenshots/topology.png)

### 2. Running Containers

![Running containers](screenshots/containers.png)

### 3. SSH Connectivity to R1 and R2

![SSH connectivity](screenshots/ssh-connectivity.png)

### 4. Multi-Device Automation Execution

![Automation output](screenshots/automation-output.png)

### 5. Generated Routing Table Backups

![Backup files](screenshots/backup-files.png)

## Learning Outcomes

- Understanding multi-device network automation.
- Using Netmiko for SSH-based network management.
- Automating command execution across multiple routers.
- Generating timestamped network data backups.
- Implementing basic error handling in automation scripts.

## Scope and Limitations

This exercise collects routing-table outputs. It does not yet create complete router configuration backups or restore configurations.

## Conclusion

Successfully implemented a Python-based multi-device automation script using Netmiko and FRRouting. The script connects to two routers, retrieves their routing tables, and stores the results as timestamped backup files.
