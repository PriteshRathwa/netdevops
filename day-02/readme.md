# Day 2 – Python for Network Automation

## Overview

Day 2 focused on using Python for basic network automation and network diagnostics.

The objective was to explore Python modules that help automate common networking tasks, such as IP address calculations, connectivity checks, and DNS resolution.

## Technologies & Tools

- Python 3
- `ipaddress`
- `subprocess`
- `socket`
- Linux
- Git and GitHub

## Tasks Completed

### 1. IP Address and Subnet Analysis

Used Python's built-in `ipaddress` module to analyze IPv4 networks.

**Script:** `ip_network.py`

Operations performed:

- Identify network address.
- Determine subnet mask.
- Calculate broadcast address.
- Calculate total and usable IP addresses.
- Check whether an IP belongs to a subnet.

**Example output:**

```text
Network: 192.168.1.0/24
Netmask: 255.255.255.0
Broadcast: 192.168.1.255
Total addresses: 256
Usable addresses: 254
192.168.1.10 belongs to network: True
```

### 2. Network Connectivity Check

Used Python's `subprocess` module to execute system ping commands.

**Script:** `network_check.py`

Operations performed:

- Execute ping from Python.
- Check the command's return code.
- Determine whether a host is reachable.
- Report connectivity status.

The test against `192.168.1.1` returned 100% packet loss. The script correctly identified the host as unreachable.

### 3. DNS Resolution

Used Python's `socket` module to resolve a domain name into an IP address.

**Script:** `test_socket.py`

Example:

```python
import socket

hostname = "google.com"
ip_address = socket.gethostbyname(hostname)

print(f"Hostname: {hostname}")
print(f"IP Address: {ip_address}")
```

The DNS resolution test successfully returned an IP address.

## Python Modules Learned

| Module | Purpose |
|---|---|
| `ipaddress` | IP address and subnet calculations |
| `subprocess` | Execute system commands |
| `socket` | DNS resolution and network communication |

## Key Learnings

- Automating IP address calculations using Python.
- Understanding network and broadcast addresses.
- Executing Linux networking commands from Python.
- Checking host reachability programmatically.
- Performing DNS resolution using Python.
- Using Python's built-in modules for network automation.

## Project Structure

```text
day-02/
├── ip_network.py
├── network_check.py
└── test_socket.py
```

## Screenshots

Add your screenshots here:

```text
screenshots/
├── ip-network-output.png
├── network-check-output.png
└── dns-resolution-output.png
```

## Status

**Completed** – Implemented basic Python networking scripts for IP analysis, connectivity testing, and DNS resolution. Code pushed to GitHub.

## Next Step

Move toward SSH-based network automation using Python and tools such as Netmiko and Paramiko.
