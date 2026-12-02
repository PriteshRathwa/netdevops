# Day 15 – Ansible Architecture and Inventory

## Objective

Set up Ansible to manage multiple FRRouting (FRR) routers using SSH and a static inventory.

## Lab Environment

| Component | Details |
|---|---|
| OS | Arch Linux / CachyOS (KDE Plasma) |
| Network Emulator | Containerlab |
| Routing Software | FRRouting 10.7.1 |
| Automation | Ansible |
| Routers | R1, R2 |
| Authentication | SSH key-based |

## Project Structure

```text
day15/
├── inventory/
│   └── hosts.ini
├── screenshots/
├── videos/
├── ansible.cfg
└── README.md
```

## Implementation

Configured R1 and R2 in a static inventory, enabled SSH connectivity, and executed network commands using Ansible.

```bash
ansible frr_routers \
    -m ansible.netcommon.cli_command \
    -a "command='show version'"
```

Both routers successfully returned their FRRouting version information.

## Screenshots

### SSH Connectivity

![SSH connectivity](screenshots/01-ssh-connectivity.png)

### Ansible Inventory

![Ansible inventory](screenshots/02-ansible-inventory.png)

### Command Execution

![Ansible command execution](screenshots/03-ansible-command-execution.png)

## Demo

![Day 15 Ansible demo](screenshots/day-15.gif)

## Key Concepts Learned

- Ansible control node and managed nodes
- Static inventory and host grouping
- SSH-based network device access
- Ansible configuration and connection settings
- Executing commands on multiple routers
- Using `ansible.netcommon.cli_command` for network automation

## Result

Successfully established Ansible-based management of R1 and R2 using SSH.

Verified that Ansible can execute network commands on multiple FRR routers without manually connecting to each device.

