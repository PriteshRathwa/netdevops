# Day 9 – Improved Router Configuration Backups

## Objective

Improve the automated collection and backup of running configurations from multiple FRRouting routers using Python and Netmiko.

The script creates timestamped backup files, organizes them by router, verifies the saved files, and records execution details using structured logging.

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

1. Checked the status of the existing Containerlab topology.
2. Started the stopped R1 and R2 router containers.
3. Reapplied the Day 8 interface descriptions after the routers were recreated.
4. Connected to R1 and R2 using Netmiko.
5. Retrieved running configurations using `show running-config`.
6. Generated timestamped configuration backup files.
7. Stored backups in separate directories for each router.
8. Implemented exception handling and connection cleanup.
9. Verified that backup files existed and contained data.
10. Confirmed that the saved configurations contained the expected interface descriptions, IP addresses, and static routes.

## Implementation

The automation script uses:

- `ConnectHandler` to establish SSH sessions.
- A dictionary to manage multiple router connection parameters.
- `send_command()` to execute `show running-config`.
- `pathlib` to create directories and write backup files.
- `datetime` to generate timestamped filenames.
- `logging` to record execution details and errors.
- `try/except/finally` for error handling and connection cleanup.
- File existence and size checks to verify saved backups.

## Project Structure

```text
day-09/
├── config_backup.py
├── backups/
│   ├── R1/
│   │   └── running_config_<timestamp>.cfg
│   └── R2/
│       └── running_config_<timestamp>.cfg
├── logs/
│   └── config_backup_<timestamp>.log
└── README.md
```

## Screenshots

### 1. Running Containerlab Nodes

![Running containers](screenshots/containers.png)

### 2. Configuration Backup Execution

![Backup execution](screenshots/backup-execution.png)

### 3. Generated Backup Files

![Backup files](screenshots/backup-files.png)

### 4. R1 Running Configuration Backup

![R1 configuration backup](screenshots/r1-config.png)

### 5. R2 Running Configuration Backup

![R2 configuration backup](screenshots/r2-config.png)

### 6. Backup Verification

![Backup verification](screenshots/configuration-verification.png)

## Configuration Verification

### R1

- Interface eth1: `192.168.1.1/24`
- Interface eth2: `10.0.12.1/30`
- Static route: `192.168.2.0/24` via `10.0.12.2`
- Interface descriptions: `Managed by NetDevOps Day 8`

### R2

- Interface eth1: `10.0.12.2/30`
- Interface eth2: `192.168.2.1/24`
- Static route: `192.168.1.0/24` via `10.0.12.1`
- Interface descriptions: `Managed by NetDevOps Day 8`

Both latest configuration backups were inspected. Each contained the two expected interface descriptions, the original interface IP addresses, and the expected static route.

## Learning Outcomes

- Improved a multi-router configuration backup workflow.
- Generated timestamped backups without overwriting previous files.
- Organized configuration backups by network device.
- Added basic backup file verification.
- Applied exception handling and connection cleanup to the backup process.
- Used structured logging to record backup execution and failures.
- Confirmed that backups preserve the router configuration present at the time of collection.

## Conclusion

Successfully improved the Python-based router configuration backup solution using Netmiko and FRRouting. The script connects to multiple routers, retrieves their running configurations, saves timestamped backup files, and verifies that the files contain data.

The saved configurations were confirmed to include the expected interface descriptions, IP addresses, and static routes. These backups provide configuration snapshots for future inspection and the Day 10 configuration comparison lab.
