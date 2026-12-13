# Day 21 – Multi-Device Enterprise Campus Automation Pipeline Using Ansible

## Objective

Design, deploy, verify, and document an end-to-end **NetDevOps automation pipeline** across seven Cisco network devices (`R1`, `CSW-A`, `CSW-B`, `DSWA1`, `DSWA2`, `DSWB1`, `DSWB2`) running inside **Cisco Modeling Labs (CML)**.

The master workflow (`site.yml`) automates pre-change timestamped backups, Jinja2 template-driven baseline and department VLAN/ACL deployments, automated state verification with `assert`, resilient error handling (`block`/`rescue`), and consolidated Markdown compliance reporting.

## Lab Environment

| Component | Details |
| :--- | :--- |
| **Control Node OS** | CachyOS Linux (Arch-based) |
| **Automation Engine** | Ansible (`cisco.ios` collection, `libssh` transport) |
| **Simulator** | Cisco Modeling Labs (CML) via Cisco DevNet Sandbox VPN |
| **Network OS** | Cisco IOSv (`R1`), IOS-XE / CAT8000V (`CSW-A`, `CSW-B`), IOSvL2 (`DSWA1`–`DSWB2`) |
| **Access Method** | Static PAT Jump Gateway on `R1` (`10.10.20.171` ports `22`, `2201`–`2206`) |
| **Authentication** | Ansible Vault (`group_vars/cisco.yml`) + legacy SSH cipher negotiation |

## Network Architecture & Topology

![Day 21 Topology](topology.png)

### Device Inventory & Addressing Plan

| Hostname | Platform | Role | Internal IP / Interface | External SSH Access (via R1 PAT) |
| :--- | :--- | :--- | :--- | :--- |
| **`R1`** | IOSv | WAN Edge & PAT Gateway | `10.10.20.171/24` | `10.10.20.171` (Port `22`) |
| **`CSW-A`** | CAT8000V | Core Switch – Block A | `172.16.0.2/30` | `10.10.20.171` (Port `2201`) |
| **`CSW-B`** | CAT8000V | Core Switch – Block B | `172.16.0.6/30` | `10.10.20.171` (Port `2202`) |
| **`DSWA1`** | IOSvL2 | Multilayer Switch A1 (`DEPT_HR`) | `172.16.11.2/30` | `10.10.20.171` (Port `2203`) |
| **`DSWA2`** | IOSvL2 | Multilayer Switch A2 (`DEPT_FINANCE`) | `172.16.21.2/30` | `10.10.20.171` (Port `2204`) |
| **`DSWB1`** | IOSvL2 | Multilayer Switch B1 (`DEPT_ENG`) | `172.16.31.2/30` | `10.10.20.171` (Port `2205`) |
| **`DSWB2`** | IOSvL2 | Multilayer Switch B2 (`DEPT_IT`) | `172.16.41.2/30` | `10.10.20.171` (Port `2206`) |

### Department VLAN & Security Segmentation

| Switch | Department | VLAN ID | VLAN Name | SVI Gateway | Subnet | End Host (`Gi0/1`) | Inter-VLAN ACL Policy |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`DSWA1`** | Human Resources | `10` | `DEPT_HR` | `172.16.10.1/24` | `172.16.10.0/24` | `desktop-0` | Permit `DEPT_IT` & WAN; Deny peer VLANs |
| **`DSWA2`** | Finance | `20` | `DEPT_FINANCE` | `172.16.20.1/24` | `172.16.20.0/24` | `desktop-1` | Permit `DEPT_IT` & WAN; Deny peer VLANs |
| **`DSWB1`** | Engineering | `30` | `DEPT_ENG` | `172.16.30.1/24` | `172.16.30.0/24` | `desktop-2` | Permit `DEPT_IT` & WAN; Deny peer VLANs |
| **`DSWB2`** | IT & Shared Servers | `40` | `DEPT_IT` | `172.16.40.1/24` | `172.16.40.0/24` | `server-0` | Unfiltered shared service subnet |

## What Was Configured

### 1. Global Device Baseline (All 7 Devices – `base_ios.j2`)
* **Standardized Hostnames & Domain:** Configured device hostnames (`R1`, `CSW-A`, `CSW-B`, `DSWA1`–`DSWB2`), domain name (`lab.local`), and disabled DNS lookups (`no ip domain-lookup` on IOS / `no ip domain lookup` on IOS-XE).
* **Logging & Timestamps:** Enabled millisecond debug/log timestamps (`service timestamps log datetime msec`) and buffered informational logging (`16384` bytes).
* **Console & VTY Security:** Enforced SSH-only remote management (`transport input ssh`), `logging synchronous`, and 15-minute idle timeouts on console lines.
* **Standardized Interface Descriptions:** Labeled all WAN, core peer, transit `/30`, and host-facing interfaces (`LINK-TO-CSW-A`, `UPLINK-TO-R1`, `DOWNLINK-TO-DSWA1`, etc.) from `host_vars`.

### 2. WAN Edge & Remote Management Gateway (`R1`)
* **Static PAT Jump Gateway:** Configured TCP port forwarding on `10.10.20.171` (ports `2201`–`2206`) mapped to port `22` on each internal switch so Ansible reaches the entire lab over a single sandbox IP.
* **OSPF Default Route Injection:** Advertised `default-information originate` into OSPF Area 0 so downstream devices route return SSH traffic back to the DevNet VPN client subnet.

### 3. Core Layer (`CSW-A` & `CSW-B` – `core_links.j2`)
* **Direct East–West Core Inter-Switch Link:** Configured `GigabitEthernet4` (`172.16.0.8/30`, `.9` \(\leftrightarrow\) `.10`) between `CSW-A` and `CSW-B` for direct inter-block routing and core path redundancy.
* **OSPF Area 0 Transit:** Enabled `router ospf 1` across the entire `172.16.0.0/16` address block (`network 172.16.0.0 0.0.255.255 area 0`) to peer dynamically with `R1` and all four distribution switches.

### 4. Distribution & Access Layer (`DSWA1`–`DSWB2` – `department_vlans.j2` & `department_acls.j2`)
* **Routed Layer 3 Uplinks:** Configured `GigabitEthernet0/0` as a pure Layer 3 routed uplink (`no switchport`) with `/30` point-to-point addressing (`172.16.11.2/30` through `172.16.41.2/30`), eliminating Spanning Tree blocked ports and Router-on-a-Stick bottlenecks.
* **Department VLANs & SVIs:** Created local department VLANs (`10`, `20`, `30`, `40`) with explicit `exit` database commits and active Layer 3 SVI gateways (`172.16.10.1/24` through `172.16.40.1/24`).
* **Automated DHCP Services:** Configured DHCP pools (`DEPT_HR_POOL`, `DEPT_FINANCE_POOL`, `DEPT_ENG_POOL`, `DEPT_IT_POOL`) with gateway exclusions so end hosts (`desktop-0`–`2` and `server-0`) automatically lease IP addresses.
* **Edge Access Ports:** Configured `GigabitEthernet0/1` with `switchport mode access`, department VLAN assignment, and `spanning-tree portfast`.
* **Inter-VLAN Security Segmentation (Extended ACLs):** Applied inbound Extended ACLs (`DEPT_HR_IN`, `DEPT_FINANCE_IN`, `DEPT_ENG_IN`) on user SVIs (`Vlan10`, `Vlan20`, `Vlan30`) permitting access to shared IT servers (`172.16.40.0/24`) and external networks while blocking lateral traffic between user departments.

## Project Structure

```text
day-21/
├── ansible.cfg                        # libssh & connection timeout configuration
├── inventory.ini                      # Role-based groups (edge_routers, core_switches, dist_switches)
├── site.yml                           # Master 4-stage orchestration playbook
├── README.md                          # Project documentation
├── topology.png                       # CML visual topology diagram
├── diagram/                           # Exported CML topology YAML
├── group_vars/
│   └── cisco.yml                      # Ansible Vault-encrypted credentials & shared OS vars
├── host_vars/
│   ├── R1.yml                         # Edge router interface descriptions
│   ├── CSW-A.yml                      # Core peer link & interface parameters (Block A)
│   ├── CSW-B.yml                      # Core peer link & interface parameters (Block B)
│   ├── DSWA1.yml                      # VLAN 10 (DEPT_HR) & uplink variables
│   ├── DSWA2.yml                      # VLAN 20 (DEPT_FINANCE) & uplink variables
│   ├── DSWB1.yml                      # VLAN 30 (DEPT_ENG) & uplink variables
│   └── DSWB2.yml                      # VLAN 40 (DEPT_IT) & uplink variables
├── templates/
│   ├── base_ios.j2                    # Standardized hostname, DNS, logging, VTY & interface descriptions
│   ├── core_links.j2                  # Layer 3 core inter-switch link & OSPF Area 0 config
│   ├── department_vlans.j2            # Department VLANs, SVI gateways, DHCP pools, access ports & OSPF
│   └── department_acls.j2             # Extended ACLs isolating user departments from lateral traffic
├── playbooks/
│   ├── 00_check_connectivity.yml      # Pre-flight SSH/CLI reachability test
│   ├── 01_backup_configs.yml          # Stage 1: Critical pre-change timestamped backups
│   ├── 02_deploy.yml                  # Stage 2: Template rendering & resilient config deployment
│   ├── 03_verify.yml                  # Stage 3: Automated state validation with assert & rescue
│   └── 04_report.yml                  # Stage 4: Consolidated Markdown compliance reporting
│   └── rollback.yml                   # for rolling back to backup configs
├── backups/                           # Timestamped running-configuration snapshots
├── reports/                           # Generated Markdown execution & audit reports
└── screenshots/                       # Execution demos & terminal screenshots
```

## Automation Pipeline Implementation (`site.yml`)

- **Stage 1 – Configuration Backup (`01_backup_configs.yml`):** Connected to all seven devices, retrieved active running configurations, saved non-overwriting timestamped `.cfg` files under `backups/<YYYY-MM-DD>/`, and enforced `any_errors_fatal: true` to halt deployment if critical backups fail.
- **Stage 2 – Configuration Deployment (`02_deploy.yml`):** Loaded group and host variables, dynamically rendered Jinja2 templates (`base_ios.j2`, `core_links.j2`, `department_vlans.j2`, and `department_acls.j2`), deployed configurations idempotently via `cisco.ios.ios_config`, and saved modified startup configs.
- **Stage 3 – Configuration Verification (`03_verify.yml`):** Queried operational states (`show running-config`, `show interfaces description`, `show vlan id`, `show ip interface brief`) and validated expected hostnames, descriptions, active VLANs, and `up/up` SVIs using `ansible.builtin.assert` inside `block`/`rescue` error handlers.
- **Stage 4 – Consolidated Reporting (`04_report.yml`):** Collected per-device facts (`backup_status`, `deploy_status`, `verify_status`) across all hosts and generated a timestamped Markdown compliance summary in `reports/`.

## Execution

```bash
# Run the complete 4-stage end-to-end automation workflow
ansible-playbook -i inventory.ini site.yml --ask-vault-pass

# Dry-run preview (Check Mode with Diff) before applying changes
ansible-playbook -i inventory.ini playbooks/02_deploy.yml --check --diff --ask-vault-pass
```

## Verification

```bash
# Verify generated backup files
find backups/ -type f
ls -lh backups/

# Inspect generated compliance report
cat reports/automation_report_*.md

# Verify end-to-end OSPF routing and DHCP leases
ansible dist_switches -i inventory.ini -m cisco.ios.ios_command -a "commands='show ip route ospf|show ip dhcp binding'" --ask-vault-pass
```

## Key Concepts Learned

* **Multi-Tier Campus Design:** Implementing a routed access / collapsed core architecture (`no switchport` `/30` uplinks + OSPF Area 0) with department-level VLANs, SVIs, DHCP pools, and Extended ACL isolation.
* **Cross-Platform IOS vs. IOS-XE Templating:** Handling syntax differences (`no ip domain-lookup` on IOS vs. `no ip domain lookup` on IOS-XE) and explicit `config-vlan` `exit` commits inside Jinja2 templates.
* **Ansible Vault & Inventory Structuring:** Organizing `group_vars/`, `host_vars/`, and encrypted credentials for multi-platform Cisco environments (`IOSv`, `IOSvL2`, `CAT8000V`).
* **Resilient Pipeline Engineering:** Enforcing fail-fast pre-change backups (`any_errors_fatal`), `block`/`rescue` per-device error handling, `assert` state validation, and automated Jinja2 Markdown reporting.
* **VPN & Legacy SSH Interoperability:** Configuring static PAT port forwarding, OSPF default route origination (`default-information originate`), and `libssh` cipher compatibility on modern Linux control nodes.

## Result

Successfully built, deployed, and verified a four-stage Ansible automation pipeline across seven Cisco routers and switches in CML—achieving automated DHCP assignment, end-to-end OSPF routing to shared IT servers (`172.16.40.2`), Extended ACL isolation between user departments, and automated compliance reporting from a single `site.yml` entrypoint.


## Screenshots and Demo

#### LAB SETUP
![Day 21 Execution](screenshots/lab_setup.gif)

#### CONNECTIVITY CHECK
![Day 21 conenctivity test](screenshots/conenctivity_run.gif)

#### FULL PLAYBOOK DEPLOYMENT
![Day 21 playbook run](screenshots/full_playbook_run.gif)

#### UPDATED CONFIG
![Day 21 config check](screenshots/config_check.gif)

