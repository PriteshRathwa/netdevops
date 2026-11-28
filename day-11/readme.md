# Day 11 – Paramiko Fundamentals

## Objective

Learn and implement SSH-based network automation using Python and Paramiko.

The script connects to multiple FRRouting routers using SSH key-based authentication, executes remote commands, retrieves running configurations, and saves timestamped configuration backups.

The lab demonstrates how Paramiko provides direct control over SSH connections and remote command execution without relying on Netmiko's network device abstractions.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | Arch Linux |
| Network emulator | Containerlab |
| Routing software | FRRouting 10.7.1 |
| Automation library | Paramiko |
| Programming language | Python 3.14.10 |
| Authentication | SSH key-based authentication |
| SSH client | Paramiko SSHClient |
| Remote command execution | Paramiko exec_command() |

## Network Devices

| Device | Management IP |
|---|---|
| R1 | 172.20.20.4 |
| R2 | 172.20.20.5 |

## Tasks Completed

1. Verified SSH connectivity to R1 and R2 using the existing SSH private key.
2. Resolved an SSH host-key mismatch on R1 after verifying the new host key fingerprint.
3. Installed and verified the Paramiko library in the Python environment.
4. Created a dedicated Day 11 automation script named `paramiko_automation.py`.
5. Configured a router inventory containing R1 and R2 management addresses and SSH credentials.
6. Established SSH connections using Paramiko's `SSHClient`.
7. Authenticated to both routers using public-key authentication.
8. Executed `vtysh -c 'show running-config'` remotely using Paramiko's `exec_command()`.
9. Retrieved the running configurations from both routers.
10. Saved timestamped configuration backups in separate router directories.
11. Verified that the configuration backup files were created successfully and contained data.
12. Implemented structured logging for connection events, backup operations, and failures.
13. Added exception handling and SSH connection cleanup using `try/except/finally`.
14. Confirmed that both router backups completed successfully.

## Implementation

The automation script uses:

- `paramiko.SSHClient()` to create SSH client instances.
- `client.connect()` to establish SSH connections using public-key authentication.
- `key_filename` to specify the existing SSH private key.
- `client.exec_command()` to execute remote commands on the routers.
- `stdout.read()` and `stderr.read()` to collect command output and errors.
- `recv_exit_status()` to check the remote command's exit status.
- `pathlib.Path` to create backup directories and save configuration files.
- `datetime` to generate timestamped backup filenames and log filenames.
- `logging` to record execution details, connection status, and errors.
- `try/except/finally` for error handling and connection cleanup.
- A router inventory dictionary to manage multiple devices.
- Separate backup results for each router to ensure that one router's failure does not prevent the other from being processed.
- `client.close()` to close SSH connections after each backup operation.

## Project Structure

```text
day-11/
├── paramiko_automation.py
├── backups/
│   ├── R1/
│   │   └── running_config_20261127_174025.cfg
│   └── R2/
│       └── running_config_20261127_174025.cfg
├── logs/
│   └── paramiko_<timestamp>.log
├── screenshots/
└── README.md
```

## Screenshots

### 1. Paramiko Automation Execution

![Paramiko automation execution](screenshots/paramiko-execution.png)

### 2. SSH Authentication and Router Connections

![SSH authentication and router connections](screenshots/ssh-authentication.png)

### 3. Generated Configuration Backups

![Generated configuration backups](screenshots/configuration-backups.png)

### 4. Retrieved Running Configuration R1

![Retrieved running configuration R1](screenshots/running-configuration1.png)

### 5. Retrieved Running Configuration R2

![Retrieved running configuration R2](screenshots/running-configuration2.png)

### 6. Execution Logs and Backup Summary

![Execution logs and backup summary](screenshots/paramiko-logs.png)

## Configuration Verification

### R1

- Management IP: `172.20.20.4`
- SSH authentication: Public-key authentication successful.
- Running configuration: Retrieved successfully.
- Backup file: `backups/R1/running_config_20261127_231840.cfg`
- SSH connection: Closed successfully after backup.

### R2

- Management IP: `172.20.20.5`
- SSH authentication: Public-key authentication successful.
- Running configuration: Retrieved successfully.
- Backup file: `backups/R2/running_config_20261127_231840.cfg`
- SSH connection: Closed successfully after backup.

Both routers successfully returned their running configurations through Paramiko.

The backup files were saved in their respective router directories, and the execution logs confirmed that both backup operations completed successfully.

The final execution summary reported two successful backups and zero failures.

## Learning Outcomes

- Understood the fundamentals of SSH automation using Paramiko.
- Established SSH connections to multiple FRRouting routers using Python.
- Implemented public-key authentication using an existing SSH private key.
- Executed remote commands using Paramiko's `exec_command()` method.
- Retrieved running configurations from FRRouting routers.
- Saved timestamped configuration backups using Python.
- Implemented structured logging for SSH automation.
- Used exception handling and connection cleanup to improve automation reliability.
- Understood the differences between Netmiko's network device abstractions and Paramiko's direct SSH interface.
- Learned the importance of SSH host-key verification and secure authentication.
- Established a foundation for lower-level SSH automation and future network automation workflows.

## Conclusion

Successfully implemented and tested a Python-based SSH automation tool using Paramiko and FRRouting.

The script connects to multiple routers using SSH key-based authentication, executes remote commands, retrieves running configurations, and generates timestamped configuration backups.

The lab successfully demonstrated direct SSH connection management, remote command execution, configuration retrieval, structured logging, and connection cleanup.

Both R1 and R2 were successfully authenticated, and their running configurations were saved to separate backup files. The final execution summary confirmed two successful backups and zero failures.

The Day 11 Paramiko automation tool is complete and provides a foundation for understanding SSH automation at a lower level before moving on to NAPALM fundamentals in Day 12.
