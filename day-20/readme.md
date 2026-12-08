# Day 20 – Ansible Templates and Variables

## Objective

Automate multi-platform Cisco network configuration using Ansible, Jinja2 templates, and host/group variables.

The playbooks discover interfaces, generate platform-specific configuration files locally, deploy those files to network devices, and verify the applied interface descriptions.

## Lab Environment

| Component | Details |
|---|---|
| Host OS | CachyOS |
| Automation | Ansible |
| Template Engine | Jinja2 |
| R1 | Cisco IOS XR – Router |
| R2 | Cisco Catalyst 8000V (IOS) – Virtual Router |
| R3 | Cisco Nexus 9000 (NX-OS) – Switch |
| Connection | SSH (Network CLI) |

**Topology:** 2 routers and 1 switch running three different Cisco network operating systems.

## Project Structure

```text
day-20/
├── ansible.cfg
├── hosts.ini
├── group_vars/
│   ├── ios.yml
│   ├── iosxr.yml
│   └── nxos.yml
├── host_vars/
│   ├── R1.yml
│   ├── R2.yml
│   └── R3.yml
├── playbooks/
│   ├── discover_interfaces.yml
│   ├── generate_config.yml
│   └── deploy_config.yml
├── templates/
│   ├── ios_config.j2
│   ├── iosxr_config.j2
│   └── nxos_config.j2
├── generated/
│   ├── R1.cfg
│   ├── R2.cfg
│   └── R3.cfg
└── README.md
```

## Implementation

- Created an Ansible inventory with separate groups for IOS XR, IOS, and NX-OS devices.
- Used `group_vars` for platform-specific connection settings and network operating systems.
- Used `host_vars` for device hostnames, roles, and interface information.
- Discovered interfaces using platform-specific CLI commands.
- Created separate Jinja2 templates for IOS XR, IOS, and NX-OS.
- Rendered configuration files locally using `template` and `delegate_to: localhost`.
- Deployed configurations using platform-specific Ansible modules.
- Verified the interface descriptions on all three devices.

## Execution

```bash
ansible-playbook playbooks/discover_interfaces.yml -v
ansible-playbook playbooks/generate_config.yml -v
ansible-playbook playbooks/deploy_config.yml -v
```

## Verification

```bash
ansible-playbook playbooks/generate_config.yml --check
ansible-playbook playbooks/deploy_config.yml --syntax-check

ls -lh generated/
cat generated/R1.cfg
cat generated/R2.cfg
cat generated/R3.cfg
```

## Key Concepts Learned

- Ansible network automation
- Multi-platform Cisco inventory and host/group variables
- Jinja2 templates and variable substitution
- Interface discovery using `cli_command`
- Local configuration generation using `delegate_to`
- Platform-specific configuration modules
- Configuration deployment and verification

## Result

Successfully implemented a reusable Cisco multi-platform Ansible configuration workflow for IOS XR, IOS, and NX-OS.

The lab demonstrates automated interface discovery, configuration generation, and deployment across two routers and one network switch.

The workflow separates inventory data, templates, configuration generation, and deployment for maintainable network automation.

## Screenshots and Demo

<h1 align="center">FULL LAB GIF</h1>

<p align="center">
  <img src="./screenshots/day-20.gif" alt="Day 20 full lab" width="900">
</p>

<p align="center">
  <a href="https://github.com/PriteshRathwa/netdevops/blob/main/day-20/screenshots/day-20.mp4">▶ Watch the Complete lab video (MP4)</a>
</p>

<h1 align="center">DEPLOYMENT EXECUTION ONLY</h1>

<p align="center">
  <img src="./screenshots/deployment_only.gif" alt="Deployment execution" width="900">
</p>

<p align="center">
  <a href="https://github.com/PriteshRathwa/netdevops/blob/main/day-20/screenshots/deployment_only.mp4">▶ Watch the deployment video (MP4)</a>
</p>



### R1 DESCRIPTION BEFORE & AFTER DEPLOYMENT

![R1 change](screenshots/R1%20change.png)

### R2 DESCRIPTION BEFORE & AFTER DEPLOYMENT

![R2 change](screenshots/R2%20change.png)

### R3 DESCRIPTION BEFORE & AFTER DEPLOYMENT

![R3 change](screenshots/R3%20change.png)

### DISCOVER INTERFACES

![Interface discovery](screenshots/interface%20discovery.png)

### CONFIGURATION GENERATION

![Configuration generation](screenshots/config%20generation.png)

### CONFIG DEPLOYMENT

![Deployment execution](screenshots/deployment%20execution.png)