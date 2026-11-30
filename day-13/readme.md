# Day 13 – Multi-Device Network Automation

## Objective

Automate the collection of operational data and configuration backups from multiple FRRouting (FRR) routers using Python and Netmiko.

The script connects to R1 and R2 using SSH key-based authentication, retrieves running configurations, routing tables, and interface information, and generates timestamped configuration backups and reports.

The workflow uses reusable functions, structured logging, and exception handling to process each router independently. A failure on one router does not prevent the script from attempting to automate the remaining devices.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | Arch Linux / CachyOS |
| Python | 3.14.10 |
| Network emulator | Containerlab |
| Routing software | FRRouting (FRR) |
| Network automation | Netmiko |
| Additional library | NAPALM 5.2.0 |
| Routers | R1, R2 |
| R1 management IP | 172.20.20.4 |
| R2 management IP | 172.20.20.5 |
| Authentication | SSH public-key authentication |
| SSH username | root |
| SSH key | ~/.ssh/netdevops-lab |

## Network Topology

The Python automation script runs on the host and connects to both FRRouting routers through SSH.

```text
                 Automation Host
                 Python + Netmiko
                        |
                 SSH public key
                        |
              +---------+---------+
              |                   |
           +--+--+             +--+--+
           | R1  |             | R2  |
           | FRR |             | FRR |
           +-----+             +-----+
        172.20.20.4         172.20.20.5
```

## Project Structure

```text
day-13/
├── inventory.py
├── test_connection.py
├── multi_device_automation.py
├── backups/
│   ├── R1/
│   └── R2/
├── reports/
└── logs/
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Automation logic and multi-device processing |
| Netmiko | SSH connectivity and remote command execution |
| FRRouting | Routing platform for the lab |
| Logging | Execution tracking and troubleshooting |
| pathlib | Directory and file management |
| datetime | Timestamped backups and reports |
| NAPALM | Driver compatibility exploration |

## Implementation

### 1. Device Inventory

The `inventory.py` file defines the connection parameters for R1 and R2.

Each router has its own management IP address, while both devices use the same SSH username and private key.

The inventory is imported by the automation script, allowing the same workflow to process multiple routers without duplicating connection details.

### 2. SSH Connectivity

The `test_connection.py` script verifies connectivity to both routers using Netmiko.

The script establishes SSH connections, executes the FRR routing-table command, and displays the results.

### 3. Multi-Device Automation

The `multi_device_automation.py` script implements the following workflow:

1. Load the router inventory.
2. Initialize structured logging.
3. Connect to each router using Netmiko.
4. Retrieve the running configuration.
5. Save a timestamped configuration backup.
6. Retrieve the routing table.
7. Retrieve interface information.
8. Generate a combined router report.
9. Disconnect from the router.
10. Record the execution result.

The workflow uses exception handling to ensure that a connection or command failure on one router does not stop processing of the remaining routers.

### 4. Configuration Backups

The script saves the running configuration of each router in a separate directory.

Each backup includes a timestamp to preserve historical configurations and prevent previous backups from being overwritten.

### 5. Operational Reports

The script generates a combined report for each router containing:

- Running configuration
- Routing table
- Interface information
- Router name
- Execution timestamp

The reports are stored separately from the configuration backups.

### 6. Structured Logging

The automation script records execution details in both the terminal and a timestamped log file.

The logs include connection attempts, successful connections, data collection, backup creation, report generation, disconnection, and failures.



## Screenshots

### 1. Multi-Device Automation Execution

![Multi-device automation execution](screenshots/execution.png)

### 2. Generated Configuration Backups

![Generated configuration backups](screenshots/configuration-backups.png)

### 3. Generated Router Reports

![Generated router reports](screenshots/router-reports.png)

### 4. Structured Logging and Execution Summary

![Structured logging and execution summary](screenshots/automation-logs.png)

### 5. Combined Router Report

![Combined router report](screenshots/router-report.png)



## Results

The automation workflow successfully connected to both FRRouting routers using SSH public-key authentication.

The script retrieved running configurations, routing tables, and interface information from R1 and R2.

Timestamped configuration backups, combined operational reports, and structured log files were generated successfully.

The final execution summary was:

```text
Automation completed | Successful: 2 | Failed: 0
```

## Key Learnings

- Automating multiple routers using a centralized inventory.
- Reusing functions for SSH connectivity and command execution.
- Collecting configuration and operational data from FRRouting.
- Generating timestamped configuration backups and reports.
- Using structured logging for network automation.
- Handling connection failures independently for each device.
- Understanding the distinction between Netmiko's FRR CLI automation and NAPALM's device-driver architecture.

## NAPALM Compatibility

NAPALM 5.2.0 was installed and verified in the Python virtual environment.

However, the installed version did not provide a built-in FRRouting driver. The FRR-specific operations in this lab were therefore implemented using Netmiko.

NAPALM driver compatibility will be explored separately rather than assuming that the installed package supports FRR.

## Conclusion

Day 13 successfully combined reusable Python functions, Netmiko, structured logging, and a centralized device inventory into a multi-device network automation workflow.

The lab demonstrated how a single script can collect operational data and configuration backups from multiple FRRouting routers while maintaining separate reports and execution logs for each device.

This implementation provides a foundation for the Day 14 network automation toolkit, which will consolidate the existing automation scripts into a reusable command-line application.

