### Day 28 – Multi-Model Network API Automation Toolkit (Capstone)

#### Objective
Build a modular, YAML-driven NetDevOps CLI combining NETCONF (full running-config XML backups) and RESTCONF (multi-model configuration deployment, compliance auditing, live operational telemetry, `save-config` RPC, and automated reporting) across three Cisco IOS-XE 17.15 routers.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| Language | Python 3.14 (`argparse`, `pathlib`, `datetime`, `xml.dom.minidom`) |
| Libraries | `requests`, `urllib3`, `ncclient`, `pyyaml`, `python-dotenv` |
| Target Topology | 3× Cisco IOS-XE 17.15 (`cat8000v-0`, `CSW-A`, `CSW-B`) in CML DevNet Sandbox |
| Management Access | Static PAT Gateway (`10.10.20.171`) — NETCONF `830/8301/8302`, RESTCONF `443/4431/4432`, SSH `22/2201/2202` |
| Data Models | `ietf-interfaces`, `ietf-ip`, `Cisco-IOS-XE-native`, `Cisco-IOS-XE-acl`, `Cisco-IOS-XE-ospf`, `Cisco-IOS-XE-ospf-oper`, `Cisco-IOS-XE-process-cpu-oper`, `cisco-ia:save-config` |

#### Project Structure
```text
day-28/
├── .env                                           # Router credentials (excluded from Git via .gitignore)
├── main.py                                        # Modular CLI (backup, apply, audit, cleanup)
├── core/
│   ├── __init__.py
│   ├── netconf_client.py                          # Full running-config XML backup (backup_running_config)
│   └── restconf_client.py                         # Multi-model RESTCONF CRUD, RPC & telemetry client
├── inventory/
│   └── desired_state.yaml                         # Single source of truth (baseline, ACL, interfaces, OSPF)
├── backups/
│   ├── cat8000v-0_running_20261221_115657.xml     # Full running-config snapshot (32k)
│   ├── CSW-A_running_20261221_115716.xml          # Full running-config snapshot (27k)
│   └── CSW-B_running_20261221_115736.xml          # Full running-config snapshot (27k)
└── reports/
    ├── compliance_report_20261221_121112.json     # Raw compliance & telemetry snapshot
    └── compliance_report_20261221_121112.md       # Generated Markdown compliance & health report
```

#### Practical Exercises
* Captured full running-config XML backups (`27k–32k`) from all three routers via NETCONF `<get-config>` (`source="running"`) and pretty-printed them with `minidom`.
* Deployed standardized system baselines (DNS domain `lab.local` and MOTD banner `AUTHORIZED ACCESS ONLY - Managed by Day 28 NetDevOps API Toolkit`) via `Cisco-IOS-XE-native` RESTCONF `PATCH`.
* Provisioned the named extended ACL `API_MGMT_FILTER` (seq `10`: permit OSPF, seq `20`: permit TCP `10.10.20.0/24` eq `443`, seq `30`: permit ICMP, seq `40`: deny IP) via `Cisco-IOS-XE-acl`.
* Created and configured `Loopback28` (`10.255.28.1/32` on `cat8000v-0`, `10.255.28.2/32` on `CSW-A`, `10.255.28.3/32` on `CSW-B`) via `ietf-interfaces` and advertised each subnet into OSPF Process 1, Area 0 via `Cisco-IOS-XE-ospf`.
* Triggered `POST /restconf/operations/cisco-ia:save-config` to persist running configurations to startup-config programmatically.
* Built a combined compliance audit and live telemetry collector verifying interfaces, MOTD banner, ACL presence, OSPF `FULL` neighbor counts (`2/2`), interface operational status/octet counters, and CPU utilization (`5s` / `1m`).
* Automated dual-format reporting (machine-readable JSON and Markdown summary/telemetry tables).

#### Running the Toolkit
Activate the parent virtual environment (`main-venv`), ensure `.env` contains `ROUTER_USER` and `ROUTER_PASS` (and stays listed in `.gitignore`), then run from inside `day-28/`:

```bash
# 1. Pre-change NETCONF full running-config backups
python main.py backup

# 2. Deploy baseline, ACL, Loopback28, OSPF networks & save-config RPC
python main.py apply

# 3. Audit configuration compliance, pull live telemetry & generate reports
python main.py audit

# 4. Target a single router (optional)
python main.py audit --device CSW-A

# 5. Remove Loopback28 and API_MGMT_FILTER (optional)
python main.py cleanup
```

*Note: `python main.py cleanup` deletes `Loopback28` and `API_MGMT_FILTER`, but does not revert the MOTD banner, DNS domain name, or OSPF `10.255.28.x` network statements—remove those via CLI if a full reset to pre-lab state is needed.*

#### CLI Verification
SSH into the routers (`ssh admin@10.10.20.171`, `-p 2201`, `-p 2202`)—the MOTD banner displays on login—and run:

```cisco
show ip interface brief
show ip access-lists API_MGMT_FILTER
show ip route ospf | include 10.255.28
```

To confirm `cisco-ia:save-config` wrote changes to NVRAM:

```cisco
show startup-config | include Loopback28|API_MGMT_FILTER
```

#### Troubleshooting Notes
* **IOS-XE 17.15 `ChunkedEncodingError` on CPU telemetry:** Querying the full `Cisco-IOS-XE-process-cpu-oper:cpu-usage/cpu-utilization` endpoint over a reused HTTP/1.1 keep-alive connection behind PAT dropped the chunked response mid-stream. Fixed in `core/restconf_client.py` by requesting `?fields=five-seconds;one-minute` on a fresh connection (`Connection: close`), with a direct-leaf fallback (`five-seconds` and `one-minute`) and `N/A` error handling so one telemetry call cannot crash the audit.

#### Key Concepts Learned
* Decoupling desired state (`desired_state.yaml`), protocol clients (`core/`), and CLI workflow orchestration (`main.py`)
* Hybrid NETCONF + RESTCONF architecture (XML full-config backups vs. JSON multi-model CRUD and telemetry)
* Navigating Cisco IOS-XE 17.15 native, ACL, OSPF, and operational YANG paths (`Cisco-IOS-XE-ospf:router-ospf/ospf/process-id`, `Cisco-IOS-XE-ospf-oper`, `Cisco-IOS-XE-process-cpu-oper`)
* Executing RESTCONF RPC operations (`cisco-ia:save-config`)
* Defensive HTTP handling for chunked operational telemetry responses behind Static PAT
* Combined compliance auditing and live telemetry reporting in JSON and Markdown

#### Verification Report Results
Results from `reports/compliance_report_20261221_121112.md` (started `2026-12-21T12:10:40`, saved at `12:11:12` — 32 seconds end-to-end across all three routers):

**Executive Summary**

| Device | Interfaces | Baseline MOTD | Security ACL | OSPF Neighbors (FULL) | CPU (5s / 1m) | Overall |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **cat8000v-0** | PASS | COMPLIANT | COMPLIANT | 2/2 | 0% / 0% | **PASS** |
| **CSW-A** | PASS | COMPLIANT | COMPLIANT | 2/2 | 2% / 0% | **PASS** |
| **CSW-B** | PASS | COMPLIANT | COMPLIANT | 2/2 | 2% / 0% | **PASS** |

**Per-Device Telemetry & Interface Details**

| Device | Interface | Config Status | Oper Status | In Octets | Out Octets | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **cat8000v-0** | `Loopback28` | COMPLIANT | up | 0 | 0 | In sync |
| **CSW-A** | `Loopback28` | COMPLIANT | up | 0 | 0 | In sync |
| **CSW-B** | `Loopback28` | COMPLIANT | up | 0 | 984 | In sync |

*`CSW-B` reporting `Out Octets: 984` (with `0` inbound octets) reflects live operational counter polling via `ietf-interfaces:interfaces-state`, typically from locally originated or control-plane/verification traffic sourced from `Loopback28`.*


#### Outcome
Completed a modular, multi-device NetDevOps API automation pipeline covering full-config backups, baseline hardening, extended ACLs, OSPF routing, config persistence, live operational telemetry, and automated compliance reporting across three Cisco IOS-XE 17.15 routers.



## Screenshots & Demo

### 1. Create Backup
![Backup Demo](screenshots/backup.gif)
![Backup Output](screenshots/backup.png)

---

### 2. Apply Configuration
![Apply Demo](screenshots/apply.gif)
![Apply Output](screenshots/apply.png)

---

### 3. Compliance Audit
![Audit Demo](screenshots/audit.gif)
![Audit Output](screenshots/audit.png)

---

### 4. Ping Tests
![Ping Test 1](screenshots/ping1.png)
![Ping Test 2](screenshots/ping2.png)
