# Enterprise Campus Network Automation Lab (CML + Ansible)

## Overview
This project documents the design, deployment, and troubleshooting of a multi-tier enterprise campus network inside **Cisco Modeling Labs (CML)**, automated remotely from a local **CachyOS Linux** workstation over a **Cisco DevNet Sandbox VPN**.

## Network Architecture & Topology
The topology follows a hierarchical campus design divided into an edge routing layer and two distribution/access blocks (**Block A** and **Block B**):

* **WAN / VPN Edge:** An External Connector in **Bridge** mode connects the virtual lab directly to the DevNet Sandbox management network (`10.10.20.0/24`), terminating on the edge router (`R1`).
* **Edge Layer (`R1`):** A Cisco `IOSv` router acting as the perimeter gateway, OSPF Area 0 backbone router, and static PAT jump gateway for external SSH automation.
* **Core Layer (`CSW-A`, `CSW-B`):** Two Cisco `CAT8000V` (IOS-XE) switches representing Block A and Block B core nodes connected to `R1` via point-to-point `/30` routed links.
* **Distribution / Access Layer (`DSWA1`, `DSWA2`, `DSWB1`, `DSWB2`):** Four Cisco `IOSvL2` switches connected to their respective core switches via routed `/30` uplinks (`no switchport`), serving end-user desktops (`desktop-0` through `desktop-2`) and a Linux server (`server-0`).

## Device Inventory & IP Addressing Plan
All internal point-to-point transit links use the `172.16.0.0/16` private address space to prevent overlap with the DevNet Sandbox (`10.10.20.0/24`) and local home networks.

| Device Name | Platform | Role | Internal IP / Interface | External SSH Access (via R1 PAT) |
| :--- | :--- | :--- | :--- | :--- |
| **R1** | IOSv | WAN Edge Router | `10.10.20.171/24` (WAN) | `10.10.20.171` (Port `22`) |
| **CSW-A** | CAT8000V | Core Switch – Block A | `172.16.0.2/30` | `10.10.20.171` (Port `2201`) |
| **CSW-B** | CAT8000V | Core Switch – Block B | `172.16.0.6/30` | `10.10.20.171` (Port `2202`) |
| **DSWA1** | IOSvL2 | Access Switch A1 | `172.16.11.2/30` | `10.10.20.171` (Port `2203`) |
| **DSWA2** | IOSvL2 | Access Switch A2 | `172.16.21.2/30` | `10.10.20.171` (Port `2204`) |
| **DSWB1** | IOSvL2 | Access Switch B1 | `172.16.31.2/30` | `10.10.20.171` (Port `2205`) |
| **DSWB2** | IOSvL2 | Access Switch B2 | `172.16.41.2/30` | `10.10.20.171` (Port `2206`) |

### Point-to-Point Subnet Allocation
* **R1 ↔ CSW-A:** `172.16.0.0/30` (`.1` to `.2`)
* **R1 ↔ CSW-B:** `172.16.0.4/30` (`.5` to `.6`)
* **CSW-A ↔ DSWA1:** `172.16.11.0/30` (`.1` to `.2`)
* **CSW-A ↔ DSWA2:** `172.16.21.0/30` (`.1` to `.2`)
* **CSW-B ↔ DSWB1:** `172.16.31.0/30` (`.1` to `.2`)
* **CSW-B ↔ DSWB2:** `172.16.41.0/30` (`.1` to `.2`)

## Automation & Remote Access Design
To keep the CML lab lightweight and conserve sandbox RAM, the Ansible control node runs directly on a local **CachyOS Linux** workstation rather than inside a virtual machine in the topology.

* **Single-IP Static PAT Gateway:** Because the DevNet VPN only routes traffic destined for `10.10.20.0/24`, `R1` translates unique TCP ports (`2201` through `2206`) on `10.10.20.171` directly to TCP port `22` on each internal core and distribution switch.
* **Dynamic Routing:** Single-area **OSPF (Area 0)** provides reachability across `R1`, `CSW-A`, and `CSW-B`, while `R1` originates a default route so downstream switches can return SSH traffic to the external VPN client subnet.
* **Role-Based Inventory:** Devices are organized into logical Ansible inventory groups (`edge_routers`, `core_switches`, and `dist_switches`) to support idempotent configuration management across both classic `IOS` and `IOS-XE` platforms.

## Key Engineering & Troubleshooting Lessons
1. **External Connector Modes:** CML defaults to `NAT` mode, which permits outbound internet access from the lab but blocks inbound SSH connections; switching to `Bridge` mode is required for external control nodes.
2. **VPN Return-Path Routing:** Internal devices drop return SSH packets destined for VPN client tunnel addresses unless the edge router advertises a default route into the internal routing domain.
3. **Sandbox Gateway Filtering:** Virtual lab gateways drop packets sourced from unbound secondary NAT addresses; binding static port-forwarding translations to the edge router's primary interface IP ensures reliable traversal.
4. **Legacy SSH Algorithm Compatibility:** Modern Linux distributions disable older cryptographic algorithms (`ssh-rsa`, `diffie-hellman-group14-sha1`, and `hmac-sha1`) by default; explicitly enabling them in the local SSH client configuration and configuring Ansible to use `libssh` allows seamless automation across mixed virtual Cisco platforms.
