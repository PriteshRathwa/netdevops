# Day 6 – Automated Network Configuration Validation

## Objective

Build a Python-based network configuration validation tool that connects to multiple routers, retrieves their running configurations, and checks whether interface IP addresses and static routes match the expected configuration.

## Environment

- **OS:** Arch Linux
- **Python:** 3.14.10
- **Automation Library:** Netmiko
- **Network Lab:** Containerlab
- **Network OS:** FRRouting 10.7.1
- **Devices:** R1 and R2

## Validation Requirements

| Router | Validation | Expected Configuration |
|---|---|---|
| R1 | eth1 IP | 192.168.1.1/24 |
| R1 | eth2 IP | 10.0.12.1/30 |
| R1 | Static route | 192.168.2.0/24 via 10.0.12.2 |
| R2 | eth1 IP | 10.0.12.2/30 |
| R2 | eth2 IP | 192.168.2.1/24 |
| R2 | Static route | 192.168.1.0/24 via 10.0.12.1 |

## Implementation

Created `config_validation.py` using Netmiko to:

1. Establish SSH connections to R1 and R2.
2. Retrieve running configurations using FRRouting.
3. Extract interface configuration blocks.
4. Compare interface IP addresses against expected values.
5. Verify static route configuration.
6. Print PASS or FAIL for each validation.
7. Generate a timestamped validation report.
8. Disconnect from each router after validation.

## Failure Detection Test

To verify that the validator detects configuration problems, the static route on R1 was temporarily removed.

**Test result:**
- R1 interface validations: PASS
- R1 static route validation: FAIL
- R2 validations: PASS
- Overall validation: FAIL

The missing route was then restored and the script was executed again.

**Recovery result:**
- All six validations: PASS
- Overall validation: PASS

## Generated Reports

Reports are saved in the `reports/` directory with timestamps.

Example:

`reports/validation_20261120_212335.txt`

## Project Structure

```text
day-06/
├── config_validation.py
├── day-06_readme.md
└── reports/
    ├── validation_20261120_212335.txt
    └── validation_20261120_212351.txt
```

## Learning Outcomes

- Automated configuration validation using Python.
- Retrieving and parsing FRRouting configurations.
- Comparing actual network configurations against expected values.
- Detecting missing static routes.
- Generating automated validation reports.
- Testing failure scenarios and verifying recovery.

## Conclusion

Successfully developed and tested a multi-router configuration validation tool. The tool detected an intentionally removed static route, reported the failure, and returned a successful validation result after the route was restored.


## Screenshots

### 1. Running Containerlab Nodes
![Running containers](screenshots/containers.png)

### 2. Successful Configuration Validation
![Validation pass](screenshots/validation-pass.png)

### 3. Failure Detection
![Validation failure](screenshots/validation-fail.png)

### 4. Failed Validation Report
![Failed validation report](screenshots/validation-report.png)

### 5. Validation After Configuration Restoration
![Restored validation report](screenshots/restored-report.png)
