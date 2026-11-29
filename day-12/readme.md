# Day 12 – NAPALM Fundamentals

## Objective

Learn the fundamentals of NAPALM and implement structured network data collection using Python and Netmiko.

The script connects to multiple FRRouting routers using SSH key-based authentication, retrieves device facts and interface information, converts CLI output into structured Python dictionaries, and saves the collected information as JSON files.

The lab demonstrates how NAPALM provides a standardized interface for retrieving network information and how structured data can be used for network validation and automation.

NAPALM 5.2.0 was installed and verified. However, a compatible FRR driver was unavailable in the lab environment. Therefore, Netmiko was used to collect real data from the FRR routers while demonstrating NAPALM's structured data collection concepts.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | Arch Linux / CachyOS |
| Network emulator | Containerlab |
| Routing software | FRRouting 10.7.1 |
| Automation library | Netmiko |
| Network automation framework | NAPALM 5.2.0 |
| Programming language | Python 3.14.10 |
| Virtual environment | main-venv |
| Authentication | SSH key-based authentication |
| SSH client | Netmiko ConnectHandler |
| Remote command execution | Netmiko send_command() |
| Data format | JSON |

## Network Devices

| Device | Management IP |
|---|---|
| R1 | 172.20.20.4 |
| R2 | 172.20.20.5 |

## Tasks Completed

1. Verified Python 3.14.10 and the existing main-venv virtual environment.
2. Verified that NAPALM 5.2.0 was installed in the Python environment.
3. Checked the availability of the NAPALM IOS driver and confirmed that it was not suitable for FRRouting.
4. Investigated NAPALM driver availability and confirmed that a compatible FRR driver was unavailable.
5. Checked for the `napalm-frr` package and confirmed that it was not available from the configured Python package index.
6. Verified SSH connectivity to R1 and R2 using the existing SSH private key.
7. Created a dedicated Day 12 automation script named `napalm_facts.py`.
8. Configured a router inventory containing R1 and R2 management addresses and SSH credentials.
9. Established SSH connections using Netmiko's `ConnectHandler`.
10. Authenticated to both routers using public-key authentication.
11. Retrieved FRRouting software version information using `vtysh -c 'show version'`.
12. Retrieved interface information using `vtysh -c 'show interface brief'`.
13. Converted the interface CLI output into structured Python dictionaries.
14. Collected interface status, VRF information, and IPv4 and IPv6 addresses.
15. Saved router facts in JSON files under the output directory.
16. Implemented structured logging for connection events, collection operations, and failures.
17. Added exception handling to manage connection and data collection failures.
18. Implemented management interface validation to check interface status and expected IP addresses.
19. Verified that both routers passed the management interface validation.
20. Confirmed that the router facts were saved successfully and the collection process completed without errors.

## Implementation

The automation script uses:

- `ConnectHandler()` to establish SSH connections to the FRR routers.
- `device_type` to specify the Linux SSH connection type.
- `host`, `username`, and `key_file` to configure router connection details.
- `send_command()` to execute remote commands on the routers.
- `vtysh -c 'show version'` to retrieve FRRouting software information.
- `vtysh -c 'show interface brief'` to retrieve interface information.
- `parse_interfaces()` to convert CLI output into structured Python dictionaries.
- `json.dump()` to save collected router facts in JSON format.
- `pathlib.Path` to create output directories and manage JSON files.
- `datetime` to generate collection timestamps.
- `logging` to record connection events, collection status, and errors.
- `try/except` to handle connection and data collection failures.
- `validate_interfaces()` to verify the management interface status and expected IP address.
- A router inventory dictionary to manage multiple devices.
- Separate collection operations for each router so that one router's failure does not prevent the other from being processed.
- Context manager-based connection handling to close SSH connections after collection.

## Project Structure

```text
day-12/
├── napalm_facts.py
├── output/
│   ├── r1_facts.json
│   └── r2_facts.json
├── screenshots/
└── README.md
```

## Screenshots


### 1. Router Facts Collection Execution
![Router facts collection execution](screenshots/execution.png)

### 2. Generated Router Facts JSON Files
![Router facts collection execution](screenshots/facts-collection.png)

### 3. Structured Interface Information
![Structured interface information](screenshots/structured-interfaces-R1.png)
![Structured interface information](screenshots/structured-interfaces-R2.png)

### 4. Management Interface Validation and Execution Summary
![Management interface validation and execution summary](screenshots/interface-validation.png)

## Configuration Verification

### R1

- Management IP: `172.20.20.4`
- FRRouting version: `10.7.1`
- SSH authentication: Public-key authentication successful.
- Management interface: `eth0`
- Interface status: UP
- Expected management IP: `172.20.20.4/24`
- IPv6 address: `3fff:172:20:20::4/64`
- Interface validation: PASS
- Output file: `output/r1_facts.json`

### R2

- Management IP: `172.20.20.5`
- FRRouting version: `10.7.1`
- SSH authentication: Public-key authentication successful.
- Management interface: `eth0`
- Interface status: UP
- Expected management IP: `172.20.20.5/24`
- IPv6 address: `3fff:172:20:20::5/64`
- Interface validation: PASS
- Output file: `output/r2_facts.json`

Both routers successfully returned their software version and interface information through Netmiko.

The collected interface information was converted into structured dictionaries and saved in the respective router JSON files.

The management interface validation confirmed that both routers had their expected management IP addresses configured on `eth0`.

The final execution logs confirmed that both router facts were collected successfully and saved without errors.

## Learning Outcomes

- Understood the fundamentals of NAPALM and its network automation architecture.
- Learned the importance of platform-specific driver compatibility.
- Identified the limitations of using NAPALM with FRRouting without a compatible driver.
- Retrieved device facts and interface information from multiple FRR routers using Python.
- Established SSH connections using Netmiko and public-key authentication.
- Converted CLI output into structured Python dictionaries.
- Collected interface status, VRF information, and IPv4 and IPv6 addresses.
- Saved collected network information in JSON format.
- Implemented structured logging and exception handling for network automation.
- Validated management interface status and addressing using Python.
- Understood the difference between raw CLI output and structured network data.
- Established a foundation for future multi-device automation and network data collection workflows.

## Conclusion

Successfully implemented and tested a Python-based network facts collection tool using Netmiko and FRRouting.

The script connects to multiple routers using SSH key-based authentication, retrieves device information and interface details, converts CLI output into structured Python dictionaries, and saves the collected information as JSON files.

The lab demonstrated structured network data collection, interface validation, error handling, and reusable automation functions.

Both R1 and R2 were successfully authenticated, and their router facts were saved to separate JSON files. The final execution logs confirmed that both management interfaces passed validation and the collection process completed successfully.

Although a compatible FRR NAPALM driver was unavailable, the lab provided a practical foundation for understanding NAPALM's structured data collection concepts and their application to network automation.

The Day 12 network facts collection tool is complete and provides a foundation for multi-device automation and future NAPALM-based workflows using supported network platforms.