# Day 03 — SSH Network Automation with Netmiko

## Overview

This lab introduces network automation using Python, SSH, Netmiko, Containerlab and FRRouting (FRR).

The objective was to build a container-based network topology, configure static routing between two networks, establish SSH access to network devices, and automate router command execution using Python.

## Technologies Used

- **OS:** Arch Linux
- **Network Lab:** Containerlab
- **Container Runtime:** Docker
- **Routing Platform:** FRRouting (FRR) 10.7.1
- **Host OS:** Alpine Linux
- **Programming Language:** Python
- **Automation Library:** Netmiko
- **Remote Access:** SSH
- **Authentication:** SSH public-key authentication

## Network Topology

The lab consists of four nodes:

- 2 FRRouting routers (R1 and R2)
- 2 Alpine Linux hosts (H1 and H2)

### Topology Diagram

<!-- Add your Containerlab topology screenshot here -->

![Network Topology](screenshots/topology.png)

## IP Addressing Scheme

| Device | Interface | IP Address |
|---|---|---|
| H1 | eth1 | 192.168.1.10/24 |
| R1 | eth1 | 192.168.1.1/24 |
| R1 | eth2 | 10.0.12.1/30 |
| R2 | eth1 | 10.0.12.2/30 |
| R2 | eth2 | 192.168.2.1/24 |
| H2 | eth1 | 192.168.2.10/24 |

Container management interfaces use a separate management network.

## Static Routing Configuration

### R1

```text
ip route 192.168.2.0/24 10.0.12.2
```

### R2

```text
ip route 192.168.1.0/24 10.0.12.1
```

These static routes allow communication between the two LAN networks through R1 and R2.

## Verification and Testing

### 1. End-to-End Connectivity

Tested connectivity from H1 to H2:

```bash
docker exec clab-netdevops01-h1 ping -c 4 192.168.2.10
```

**Result:**
- 4 packets transmitted
- 4 packets received
- 0% packet loss
- Average latency: approximately 0.127 ms

<!-- Add H1-to-H2 ping screenshot here -->

![Connectivity Test](screenshots/connectivity.png)

### 2. Routing Table Verification

Verified routing tables using FRRouting:

```bash
vtysh -c "show ip route"
```

Important route codes:

| Code | Meaning |
|---|---|
| C | Connected route |
| S | Static route |
| L | Local route |
| * | Installed in forwarding table |
| > | Selected route |

<!-- Add R1 and R2 routing table screenshots here -->

![R1 Routing Table](screenshots/r1-routing.png)

![R2 Routing Table](screenshots/r2-routing.png)

### 3. Interface Verification

Command:

```bash
vtysh -c "show interface brief"
```

Verified that all required router interfaces were operational.

## SSH Configuration

Established SSH access to R1 using two different accounts:

| Account | Access |
|---|---|
| admin | FRRouting CLI |
| root | Linux shell |

Generated a dedicated SSH key pair for the NetDevOps lab:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/netdevops-lab
```

Configured public-key authentication for root access.

Example SSH connection:

```bash
ssh -i ~/.ssh/netdevops-lab root@172.20.20.4
```

<!-- Add SSH login screenshot here -->

![SSH Connection](screenshots/ssh-login.png)

## Python Network Automation with Netmiko

Used Netmiko to establish SSH connections from Python to the FRRouting router.

Planned automation tasks:

- Establish SSH connections.
- Execute FRRouting commands remotely.
- Retrieve routing table information.
- Retrieve interface information.
- Capture command output programmatically.

Example commands:

```python
connection.send_command(
    "vtysh -c 'show ip route'"
)

connection.send_command(
    "vtysh -c 'show interface brief'"
)
```

<!-- Add Netmiko execution screenshot here -->

![Netmiko Automation](screenshots/netmiko-output.png)

## Project Structure

```text
day-03/
├── configs/
│   ├── r1.cfg
│   └── r2.cfg
│
├── topology/
│   └── topology.clab.yml
│
├── netmiko_router.py
│
└── screenshots/
    ├── topology.png
    ├── connectivity.png
    ├── r1-routing.png
    ├── r2-routing.png
    ├── ssh-login.png
    └── netmiko-output.png
```

## Key Learnings

- Understanding Containerlab architecture and container-based network labs.
- Deploying FRRouting routers and Linux hosts.
- Configuring static routing between separate LANs.
- Understanding management and data-plane networking.
- Troubleshooting Linux routing and default gateway conflicts.
- Establishing SSH access to network devices.
- Understanding SSH key-based authentication.
- Using Python and Netmiko for network device automation.

## Next Steps

- Automate multiple routers using Python.
- Collect network device information automatically.
- Implement automated configuration backups.
- Introduce Ansible for network configuration management.
- Integrate network automation with GitHub Actions.

---

**Status:** Network topology deployed and connectivity verified. SSH access established. Python Netmiko automation being implemented.

**Project:** NetDevOps Learning Journey
