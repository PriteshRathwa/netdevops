# Day 5 – Automated Router Configuration Backups

## Objective

Automate the collection and backup of running configurations from multiple FRRouting routers using Python and Netmiko.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | Arch Linux |
| Network emulator | Containerlab |
| Routing software | FRRouting 10.7.1 |
| Automation library | Netmiko |
| Programming language | Python 3.14.10 |
| Authentication | SSH key-based authentication |

## Network Devices

| Device | Management IP |
|---|---|
| R1 | 172.20.20.4 |
| R2 | 172.20.20.5 |

## Tasks Completed

1. Verified the existing Containerlab topology.

2. Established SSH connections to R1 and R2.
3. Used Netmiko to execute FRRouting commands remotely.
4. Retrieved running configurations using `show running-config`.
5. Generated timestamped configuration backup files.
6. Stored backups in separate directories for each router.
7. Implemented exception handling and connection cleanup.
8. Verified saved configurations against the expected interface addresses and static routes.

## Implementation

The automation script uses:

- `ConnectHandler` to establish SSH sessions.
- A dictionary to manage multiple router connection parameters.
- `send_command()` to execute `show running-config`.
- `pathlib` to create directories and write backup files.
- `datetime` to generate timestamped filenames.
- `try/except/finally` for error handling and connection cleanup.

## Project Structure

```text
day-05/
├── config_backup.py
├── backups/
│   ├── R1/
│   │   └── running_config_<timestamp>.cfg
│   └── R2/
│       └── running_config_<timestamp>.cfg
└── README.md
```
## Screenshots

### 1. Running Containerlab Nodes
![Running containers](screenshots/containers.png)

### 2. Configuration Backup Execution
![Backup execution](screenshots/backup-execution.png)

### 3. Generated Backup Files
![Backup files](screenshots/backup-files.png)

### 4. R1 Running Configuration
![R1 configuration](screenshots/r1-config.png)

### 5. R2 Running Configuration
![R2 configuration](screenshots/r2-config.png)


## Configuration Verification

### R1

- Interface eth1: `192.168.1.1/24`
- Interface eth2: `10.0.12.1/30`
- Static route: `192.168.2.0/24` via `10.0.12.2`

### R2

- Interface eth1: `10.0.12.2/30`
- Interface eth2: `192.168.2.1/24`
- Static route: `192.168.1.0/24` via `10.0.12.1`

Both configuration backups were inspected and matched the expected lab configuration.

## Learning Outcomes

- Automated running-configuration collection across multiple routers.
- Used Netmiko for SSH-based network device management.
- Generated timestamped configuration backups.
- Organized backups by network device.
- Applied exception handling to automation workflows.
- Distinguished routing-table collection from full running-configuration collection.

## Conclusion

Successfully implemented a Python-based router configuration backup solution using Netmiko and FRRouting. The script connects to multiple routers, retrieves their running configurations, and saves timestamped backup files for future inspection and recovery.
