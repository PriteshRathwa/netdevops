# Day 19 – Configuration Backups Using Ansible

## Objective

Automate running configuration backups from multiple FRRouting routers (R1 and R2) using Ansible.

The playbook retrieves running configurations, generates timestamped backup files, organizes them by router, and verifies successful backup creation.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | arch Linux |
| Automation | Ansible |
| Network OS | FRRouting 10.7.1 |
| Routers | R1, R2 |
| Connection | SSH (Network CLI) |
| Authentication | SSH key-based |

## Project Structure

```text
day-19/
├── ansible.cfg
├── hosts.ini
├── playbooks/
│   └── backup_config.yml
├── backups/
│   ├── R1/
│   └── R2/
└── README.md
```

## Implementation

- Connected to multiple routers using Ansible.
- Retrieved running configurations using `cli_command`.
- Generated timestamped backup filenames.
- Saved backups locally using `copy` and `delegate_to`.
- Verified backup file existence and size using `stat` and `assert`.
- Preserved previous backups without overwriting them.

## Execution

```bash
ansible-playbook playbooks/backup_config.yml -v
```

## Verification

```bash
find backups/ -type f
ls -lh backups/R1/ backups/R2/
```


## Key Concepts Learned

- Ansible network automation
- Retrieving running configurations
- Registered variables and `set_fact`
- Timestamped backup generation
- Local file operations using `delegate_to`
- Backup verification using `stat` and `assert`
- Multi-router configuration management

## Result

Successfully implemented automated, timestamped configuration backups for multiple FRRouting routers using Ansible.


## Screenshots and Demo

![Day 19 execution Demo](screenshots/day-19.gif)
![Day 19 tree](screenshots/tree.png)
![Day 19 execution](screenshots/execute.png)