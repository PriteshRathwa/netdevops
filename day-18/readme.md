# Day 18 – Automating Router Configuration with Ansible

## Objective

Automate loopback interface configuration on multiple FRRouting routers (R1 and R2) using Ansible.

The playbook deploys router-specific configurations, verifies interface addresses, validates successful deployment, and generates individual JSON reports.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | Ubuntu Linux |
| Automation | Ansible |
| Network OS | FRRouting 10.7.1 |
| Devices | R1 and R2 |
| Connection | SSH using network_cli |
| Configuration | Ansible Playbooks |

## Key Concepts Learned

- Ansible network configuration using `cli_config`
- Executing commands using `cli_command`
- Managing router-specific variables
- Configuration verification using assertions
- Testing repeat execution
- Generating JSON reports using Ansible

## Project Structure

```text
day-18/
├── ansible.cfg
├── hosts.ini
├── group_vars/
│   └── routers.yml
├── playbooks/
│   └── configure_routers.yml
├── reports/
│   ├── R1_report.json
│   └── R2_report.json
└── README.md
```

## Result

Successfully configured and verified loopback interfaces on both routers.

- R1: `10.10.10.1/32`
- R2: `10.10.10.2/32`

Generated individual JSON reports containing router information, interface details, verification status, and timestamps.

## Screenshots and Demo

![Day 18 Ansible Automation Demo](screenshots/day-18.gif)
![Day 18 router 1 loopback 0](screenshots/updated_r1_l0_interface.png)
![Day 18 router 2 loopback 0](screenshots/updated_r2_l0_interface.png)