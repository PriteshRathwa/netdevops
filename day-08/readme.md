# Day 8 — Network Configuration Automation with Netmiko

## Objective

Automate network configuration deployment on multiple FRRouting (FRR) routers using Python and Netmiko.

The script connects to R1 and R2 using SSH public-key authentication, deploys interface descriptions through the FRR CLI, verifies the applied configurations, and records execution details using structured logging.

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

1. Created a Python script for automated configuration deployment.
2. Established SSH connections to R1 and R2 using Netmiko.
3. Created a router inventory for managing multiple devices.
4. Automated interface description configuration on both routers.
5. Executed FRR configuration commands through `vtysh`.
6. Implemented automated post-deployment configuration verification.
7. Added structured logging and exception handling.
8. Verified that existing interface IP addresses and static routes remained intact.
9. Troubleshot and restored missing host-side IPv4 configuration.
10. Verified end-to-end connectivity between H1 and H2.

## Implementation

The automation uses the `deploy_configuration()` function to connect to each router and deploy configuration commands.

The following interface descriptions were applied to both R1 and R2:

```text
interface eth1
 description Managed by NetDevOps Day 8
 exit

interface eth2
 description Managed by NetDevOps Day 8
 exit
```

Since Netmiko uses the Linux shell driver for these FRR containers, configuration commands are executed through a single `vtysh` invocation using multiple `-c` arguments.

The script also implements a `verify_configuration()` function that:

- Connects to the router.
- Retrieves the running configuration.
- Checks for the expected interface names and descriptions.
- Reports verification success or failure.
- Handles exceptions and disconnects cleanly.

Running configuration is retrieved using:

```bash
vtysh -c 'show running-config'
```

## Logging

Python's logging module records:

- Configuration deployment initialization
- Router inventory loading
- SSH connection attempts
- Successful authentication and connections
- Configuration command execution
- Deployment success or failure
- Post-deployment verification results
- Disconnections and errors

Logs are stored in the `logs/` directory with timestamps.

## Verification

Successfully tested the configuration deployment against both routers.

- SSH public-key authentication succeeded on R1 and R2.
- Interface descriptions were deployed successfully on both routers.
- Automated configuration verification passed on R1 and R2.
- Existing interface IP addresses remained unchanged.
- Existing static routes remained intact.
- R1-R2 transit connectivity was verified successfully.
- H1-to-H2 connectivity was restored and tested successfully.
- H2-to-H1 connectivity was restored and tested successfully.

During troubleshooting, both hosts were found to have missing data-plane IPv4 addresses on their `eth1` interfaces.

Restored the host IP addresses and routes:

**H1:**

```bash
ip addr add 192.168.1.10/24 dev eth1
ip route add 192.168.2.0/24 via 192.168.1.1
```

**H2:**

```bash
ip addr add 192.168.2.10/24 dev eth1
ip route add 192.168.1.0/24 via 192.168.2.1
```

After restoration, bidirectional connectivity tests passed.

Note: Host-side changes were applied at runtime and are not persistent across container recreation.

## Project Structure

```text
day-08/
├── config_deploy.py
├── logs/
│   └── config_deploy_<timestamp>.log
├── screenshots/
│   ├── containers.png
│   ├── deployment-output.png
│   ├── r1-running-config.png
│   ├── r2-running-config.png
│   ├── connectivity-test.png
│   └── deployment-logs.png
└── README.md
```

## Screenshots

### 1. Running Containerlab Nodes

![Running containers](screenshots/containers.png)

### 2. Configuration Deployment and Verification

![Configuration deployment](screenshots/deployment-output.png)

### 3. R1 Running Configuration

![R1 running configuration](screenshots/r1-running-config.png)

### 4. R2 Running Configuration

![R2 running configuration](screenshots/r2-running-config.png)

### 5. End-to-End Connectivity Tests

![Connectivity tests](screenshots/connectivity-test.png)

### 6. Execution Logs

![Deployment logs](screenshots/deployment-logs.png)

## Learning Outcomes

- Automating network configuration deployment using Python and Netmiko.
- Managing multiple network devices through a central inventory.
- Executing FRRouting configuration commands through `vtysh`.
- Maintaining CLI configuration context across multiple commands.
- Implementing automated post-deployment verification.
- Using structured logging and exception handling.
- Troubleshooting routing and end-to-end connectivity issues.
- Understanding the difference between management-plane and data-plane connectivity.

## Conclusion

Developed a Python-based network configuration automation script capable of deploying interface descriptions to multiple FRRouting routers, verifying the applied configurations, and recording execution details.

Successfully validated that existing router addressing and static routes remained intact and restored end-to-end connectivity between H1 and H2.

This builds on the reusable network automation toolkit developed on Day 7 and moves the project from configuration collection toward automated network configuration deployment.
