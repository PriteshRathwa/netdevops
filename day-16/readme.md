# Day 16 – YAML and Ansible Playbook Fundamentals

## Objective

Learn YAML syntax and Ansible playbook fundamentals by creating a playbook to automate network information collection from multiple FRRouting (FRR) routers.

The playbook connects to R1 and R2 using SSH, executes FRR commands through `vtysh`, and displays the collected output using Ansible tasks.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | Arch Linux / CachyOS |
| Network emulator | Containerlab |
| Routing software | FRRouting 10.7.1 |
| Automation tool | Ansible |
| Connection | SSH |
| Authentication | SSH key-based |

## Implementation

- Created a YAML-based Ansible playbook.
- Configured multi-router inventory.
- Executed `show version`, `show ip interface brief`, and `show ip route`.
- Used `register` to capture command output.
- Used `debug` to display results.
- Validated and executed the playbook.

## Execution Results

- R1: 6 tasks successful, 0 failed.
- R2: 6 tasks successful, 0 failed.
- All commands executed successfully.


## Demo

![Day 16 Ansible Automation Demo](screenshots/day-16.gif)

## Key Concepts Learned

- YAML syntax and indentation
- Ansible plays and tasks
- Ansible built-in modules
- Variables and registered output
- Multi-device automation using SSH
- Playbook execution and validation