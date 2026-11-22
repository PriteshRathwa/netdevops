# Day 7 — Network Automation Toolkit

## Objective

Refactor the network automation scripts developed in previous labs into a reusable Python toolkit.

The toolkit connects to multiple FRRouting (FRR) routers using Netmiko, executes network commands, collects routing tables, backs up running configurations, and records execution details using structured logging.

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

1. Refactored router connection logic into reusable functions.
2. Implemented reusable command execution.
3. Added structured logging to terminal and log files.
4. Created a router inventory for multiple devices.
5. Automated routing-table collection from R1 and R2.
6. Automated running-configuration backups.
7. Added exception handling and connection cleanup.

## Implementation

The toolkit uses the following reusable functions:

- `connect_to_router()` — establishes SSH connections using Netmiko.
- `execute_command()` — executes commands on connected routers and returns their output.

The toolkit collects routing information using:

```bash
vtysh -c 'show ip route'
```

It retrieves running configurations using:

```bash
vtysh -c 'show running-config'
```

Timestamped configuration backups are stored separately for each router.

## Logging

Python's logging module records:

- Toolkit initialization
- Router inventory loading
- SSH connection attempts
- Successful authentication and connections
- Command execution
- Backup file creation
- Disconnections and errors

Logs are stored in the `logs/` directory.

## Verification

Successfully tested the toolkit against both routers.

- SSH public-key authentication succeeded on R1 and R2.
- Routing tables were collected successfully.
- Running configurations were retrieved successfully.
- Configuration backups were generated for both routers.
- Connections were closed after execution.

The retrieved configurations contained the expected interface IP addresses and static routes.

## Project Structure

```text
day-07/
├── network_toolkit.py
├── backups/
│   ├── R1/
│   └── R2/
└── logs/
```

## Screenshots

### 1. Running Containerlab Nodes

![Running containers](screenshots/containers.png)

### 2. Network Automation Toolkit Execution

![Toolkit execution](screenshots/toolkit-execution.png)

### 3. Generated Backup Files

![Backup files](screenshots/backup-files.png)

### 4. Execution Logs

![Execution logs](screenshots/execution-logs.png)

## Learning Outcomes

- Writing reusable Python network automation functions.
- Managing multiple network devices through a central inventory.
- Automating network command execution with Netmiko.
- Implementing structured logging and exception handling.
- Generating timestamped configuration backups.
- Organizing network automation code and output files.

## Conclusion

Developed a reusable Python network automation toolkit capable of connecting to multiple FRRouting routers, collecting routing information, backing up running configurations, and maintaining execution logs.

This builds on the multi-device automation and configuration validation work completed in previous labs.
