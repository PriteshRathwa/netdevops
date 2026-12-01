# Day 14 — Multi-Router Network Automation Toolkit

## Objective

Build a reusable Python-based network automation toolkit that combines the network automation skills developed during Days 7–13.

The toolkit connects to multiple FRRouting (FRR) routers using Netmiko, collects network information, automates running configuration backups, compares configurations, and generates structured reports.

The project integrates reusable functions, multi-router inventory management, structured logging, and exception handling into a single automation workflow.

## Environment

- OS: Arch Linux / CachyOS
- Python: 3.14.10
- Network automation: Netmiko
- Network simulation: Containerlab
- Routing platform: FRRouting 10.7.1
- Routers: R1 and R2
- Authentication: SSH public-key authentication

## Network Topology

The lab uses the Containerlab topology created on Day 3.

- R1 management IP: `172.20.20.4`
- R2 management IP: `172.20.20.5`
- R1-R2 transit network: `10.0.12.0/30`
- R1 LAN: `192.168.1.0/24`
- R2 LAN: `192.168.2.0/24`

## Tasks Completed

1. Created a reusable Python-based network automation toolkit.
2. Configured a centralized inventory for R1 and R2.
3. Established SSH connections using Netmiko and public-key authentication.
4. Implemented reusable router connection and command execution functions.
5. Automated running configuration backups for multiple routers.
6. Implemented timestamped backup files organized by router.
7. Automated configuration comparison using Python's `difflib` module.
8. Generated timestamped configuration comparison reports.
9. Collected router interface information and IPv4 routing tables.
10. Saved collected network information as JSON reports.
11. Implemented structured logging and exception handling.
12. Integrated the automation functions into a single main execution workflow.
13. Verified successful execution on R1 and R2.

## Implementation

The toolkit is organized into three Python files, each responsible for a specific part of the automation workflow.

### Router Inventory

The `inventory.py` file defines the router connection details and output directories.

The inventory contains:

- Router hostname and management IP address
- SSH username and authentication settings
- SSH private key location
- Netmiko device type
- Backup, report, and log directory paths

### Reusable Network Functions

The `network_toolkit.py` file contains the reusable automation functions.

| Function | Purpose |
|---|---|
| `connect_router()` | Establishes SSH connections to routers. |
| `execute_command()` | Executes remote commands and returns output. |
| `backup_configuration()` | Saves timestamped running configuration backups. |
| `compare_configurations()` | Compares the latest two backups and generates reports. |

The `connect_router()` function establishes an SSH connection using the router inventory.

The `execute_command()` function executes the requested command and disconnects cleanly after execution.

### Network Data Collection

The `collect_network_data()` function in `main.py` retrieves interface information and IPv4 routing tables from each router.

The following FRR commands are executed:

```bash
vtysh -c 'show interface brief'
```

```bash
vtysh -c 'show ip route'
```

The collected information is saved as JSON files in the `reports/` directory.

### Configuration Backups

The `backup_configuration()` function retrieves the running configuration using:

```bash
vtysh -c 'show running-config'
```

Each backup is saved with a timestamp and organized by router.

Example:

```text
backups/
├── R1/
│   └── running_config_20261129_221746.txt
└── R2/
    └── running_config_20261129_221747.txt
```

The function also verifies that the saved backup file is not empty.

### Configuration Comparison

The `compare_configurations()` function identifies the latest two backups for each router and compares their contents using Python's `difflib` module.

The comparison report identifies:

- Configuration lines added since the previous backup.
- Configuration lines removed from the previous backup.
- Unchanged configurations.

Reports are generated in the `reports/` directory with timestamps.

## Logging

Python's logging module records:

- Automation initialization and completion
- Router inventory and connection attempts
- Successful SSH authentication and connections
- Command execution results
- Configuration backup creation
- Configuration comparison results
- Exceptions and execution failures
- Router disconnections

Logs are stored in `logs/automation.log` with timestamps and log levels.

The logging configuration uses both a file handler and a console handler.

## Verification

Successfully executed the complete automation workflow against both routers.

- SSH public-key authentication succeeded on R1 and R2.
- Interface information was collected from both routers.
- IPv4 routing tables were retrieved successfully.
- Running configuration backups were generated for both routers.
- Configuration comparison reports were generated successfully.
- Network data was saved as JSON files.
- Structured logging recorded the automation execution.
- Both routers completed processing without errors.

The final execution log confirmed:

```text
2026-11-29 22:17:47,942 | INFO | Day 14 automation completed
```

The generated output included two new configuration backups, two configuration comparison reports, two network data JSON files, and the automation log.

## Project Structure

```text
day-14/
├── inventory.py
├── network_toolkit.py
├── main.py
├── requirements.txt
├── backups/
│   ├── R1/
│   │   └── running_config_<timestamp>.txt
│   └── R2/
│       └── running_config_<timestamp>.txt
├── reports/
│   ├── R1_network_data.json
│   ├── R2_network_data.json
│   ├── R1_config_diff_<timestamp>.txt
│   └── R2_config_diff_<timestamp>.txt
├── logs/
│   └── automation.log
├── screenshots/
└── README.md
```

## Screenshots

### 1. Router Connectivity

![Router connectivity](screenshots/router-connectivity.png)

### 2. Configuration Backups

![Configuration backups](screenshots/configuration-backups.png)

### 3. Configuration Comparison Reports

![Configuration comparison](screenshots/configuration-comparison.png)

### 4. Network Data Collection

![Network data collection](screenshots/network-data.png)

### 5. Complete Automation Execution

![Automation execution](screenshots/automation-execution.png)

### 6. Execution Logs

![Automation logs](screenshots/automation-logs.png)

## Learning Outcomes

- Building reusable Python functions for network automation.
- Managing multiple network devices through a centralized inventory.
- Establishing SSH connections using Netmiko.
- Executing FRRouting commands through `vtysh`.
- Automating configuration backups with timestamps.
- Comparing network configurations using Python's `difflib`.
- Collecting network information and generating JSON reports.
- Implementing structured logging and exception handling.
- Integrating reusable automation functions into a complete workflow.
- Organizing a network automation project using a modular directory structure.

## Conclusion

Developed a reusable Python-based network automation toolkit capable of managing multiple FRRouting routers through a centralized inventory.

Successfully automated network data collection, running configuration backups, configuration comparison, and structured logging for R1 and R2.

The project consolidates the Python network automation skills developed during Days 7–13 into a single reusable workflow.

This completes Phase 1 of the NetDevOps journey and establishes a foundation for Ansible-based network automation in Phase 2.

