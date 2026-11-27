# Day 10 – Network Configuration Comparison

## Objective

Automate the comparison of current running configurations against previously saved backups from multiple FRRouting routers using Python and Netmiko.

The script retrieves running configurations from R1 and R2, compares them with the latest Day 9 backups, identifies configuration changes, and generates timestamped comparison reports.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | Arch Linux |
| Network emulator | Containerlab |
| Routing software | FRRouting 10.7.1 |
| Automation library | Netmiko |
| Programming language | Python 3.14.10 |
| Authentication | SSH key-based authentication |
| Comparison module | Python difflib |

## Network Devices

| Device | Management IP |
|---|---|
| R1 | 172.20.20.4 |
| R2 | 172.20.20.5 |

## Tasks Completed

1. Created a dedicated Day 10 project directory.
2. Copied the Day 9 configuration backups into the Day 10 directory.
3. Verified that the backup files contained the expected running configurations.
4. Connected to R1 and R2 using Netmiko and SSH key-based authentication.
5. Retrieved the current running configurations using `show running-config`.
6. Identified the latest configuration backup for each router.
7. Normalized the configuration output by removing generated headers and blank lines.
8. Compared the current configurations against the saved backups using Python's `difflib`.
9. Detected missing interface descriptions on R1 and R2.
10. Restored the expected interface descriptions and verified that both routers matched their backups.
11. Applied a temporary configuration change to R1 and verified that the script detected it.
12. Confirmed that R2 remained unchanged during the test.
13. Restored the original R1 configuration and verified the final baseline.
14. Generated timestamped comparison reports and execution logs.

## Implementation

The automation script uses:

- `ConnectHandler` to establish SSH sessions with multiple routers.
- A dictionary to manage router connection parameters.
- `send_command()` to execute `show running-config`.
- `pathlib` to locate configuration backups and create report directories.
- `datetime` to generate timestamped filenames.
- `difflib.unified_diff()` to compare previous and current configurations.
- Configuration normalization to remove generated headers and blank lines.
- `logging` to record execution details and errors.
- `try/except/finally` for error handling and connection cleanup.
- Separate comparison results for each router to ensure that one router's failure does not prevent the other from being processed.

## Project Structure

```text
day-10/
├── config_comparison.py
├── backups/
│   ├── R1/
│   │   └── running_config_20261126_143534.cfg
│   └── R2/
│       └── running_config_20261126_143535.cfg
├── reports/
│   ├── R1_comparison_<timestamp>.txt
│   └── R2_comparison_<timestamp>.txt
├── logs/
│   └── config_comparison_<timestamp>.log
├── screenshots/
└── README.md
```

## Screenshots

### 1. Configuration Comparison Execution

![Configuration comparison execution](screenshots/comparison-execution.png)

### 2. Initial Configuration Differences

![Initial configuration differences](screenshots/initial-differences.png)

### 3. Generated Comparison Reports

![Generated comparison reports](screenshots/comparison-reports.png)

### 4. Configuration Change Detection

![Configuration change detection](screenshots/change-detection.png)


### 5. Execution Logs

![Configuration comparison logs](screenshots/comparison-logs.png)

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

Both routers were compared against their respective Day 9 configuration backups.

The initial comparison identified missing interface descriptions on both routers. After restoring the descriptions, the comparison reported no configuration changes.

A temporary description was then added to R1's eth1 interface. The script detected the change and generated a unified diff showing the previous and current configuration.

R2 remained unchanged during the test. After restoring R1's original description, the final comparison confirmed that both routers matched their saved backups.

## Learning Outcomes

- Implemented a multi-router configuration comparison workflow using Python and Netmiko.
- Identified the latest configuration backups for individual routers.
- Retrieved live router configurations using SSH key-based authentication.
- Used Python's `difflib` to identify added and removed configuration lines.
- Normalized configuration output to avoid differences caused by generated headers.
- Generated timestamped configuration comparison reports.
- Applied exception handling and connection cleanup to the comparison process.
- Used structured logging to record successful operations and failures.
- Detected configuration drift and verified configuration restoration.
- Established a foundation for automated configuration validation and network change management.

## Conclusion

Successfully implemented and tested a Python-based network configuration comparison tool using Netmiko and FRRouting.

The script connects to multiple routers, retrieves their running configurations, compares them with previously saved backups, and generates timestamped reports identifying configuration differences.

The lab successfully demonstrated the detection of missing interface descriptions, verification of a clean configuration baseline, and identification of a temporary configuration change on R1.

The final comparison confirmed that both routers matched their Day 9 backups. These comparison reports provide a foundation for future configuration validation, drift detection, and network change management.

The Day 10 configuration comparison tool is complete and provides the next step toward a reusable multi-router network automation toolkit.
