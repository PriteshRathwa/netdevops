### Day 27 – Automating Network Configuration Through APIs

#### Objective
Separate desired network state (YAML) from automation logic (Python + RESTCONF) to build an idempotent, end-to-end configuration workflow covering apply, verify/drift detection, partial updates, and cleanup on both physical and loopback interfaces.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| Language | Python |
| HTTP Client | Requests (`requests.Session`) |
| Data Formats | YAML (`PyYAML`), JSON |
| Env Management | `python-dotenv` (`.env`) |
| Target Device | Cisco Catalyst 8000v (`10.10.20.48:443`) |
| Protocol / Model | RESTCONF / `ietf-interfaces`, `ietf-ip` |

#### Practical Exercises
* Defined a single source of truth in `inventory/interfaces.yaml` covering both a physical Ethernet interface (`GigabitEthernet2`, `iana-if-type:ethernetCsmacd`) and loopback interfaces (`Loopback742`, `Loopback743`, `iana-if-type:softwareLoopback`).
* Applied desired state via idempotent RESTCONF `PUT` (`201 Created` on new loopbacks, `204 No Content` on existing/updated interfaces).
* Verified live router state via RESTCONF `GET` with automated `[PASS]`, `[DRIFT]`, and `[MISSING]` reporting (handling IOS-XE returning `ietf-interfaces:interface` as a single-element list).
* Performed partial updates via RESTCONF `PATCH` to append `[UPDATED]` to interface descriptions while preserving existing IP addresses, masks, and `enabled` states.
* Cleaned up the sandbox cleanly by removing loopbacks via `DELETE` (`204 No Content`) and resetting `GigabitEthernet2` back to `administratively down` with no IP address via `PUT`.
* Loaded credentials securely from `.env` using `python-dotenv` (`ROUTER_USER`, `PASS`).

#### Python Automation Scripts
Scripts located in `day-27/`:
* `inventory/interfaces.yaml` – Desired-state inventory defining target router and interfaces.
* `01_apply_config.py` – Reads YAML and enforces interface configuration via RESTCONF `PUT`.
* `02_verify_state.py` – Queries the router via `GET` and validates live state against YAML.
* `03_update_interfaces.py` – Partially updates interface descriptions via RESTCONF `PATCH`.
* `04_cleanup.py` – Deletes created loopbacks and resets `GigabitEthernet2` to `admin down`.

Run:
```bash
python 01_apply_config.py
python 02_verify_state.py
python 03_update_interfaces.py
python 04_cleanup.py
```

#### Key Concepts Learned
* Desired-state automation (YAML source of truth decoupled from Python logic)
* Configuring physical (`ethernetCsmacd`) vs. virtual (`softwareLoopback`) interfaces via `ietf-interfaces`
* Idempotent `PUT` vs. partial `PATCH` vs. `DELETE` / reset behavior on Cisco IOS-XE
* Automated configuration verification and drift detection
* Defensive JSON parsing (`isinstance(..., list)` and `.get()` defaults)

#### Screenshots
**1. Apply Desired State from YAML (`01_apply_config.py`)**
**2. Automated State Verification (`02_verify_state.py`)**
**3. Partial Update via PATCH & Router Verification (`03_update_interfaces.py`)**
**4. Cleanup & Reset (`04_cleanup.py`)**

#### Outcome
Successfully built a reusable, YAML-driven RESTCONF automation workflow on Cisco IOS-XE covering the full interface configuration lifecycle.

## Screenshots & DEMO

### FULL EXECUTION
![Day 27 EXECUTION ](screenshots/day-27.gif)

### APPLY CONFIGURATION
![Create](screenshots/create.png)

### VERIFY STATES
![verify](screenshots/verify.png)

### UPDATE INTERFACE
![update interface desc](screenshots/update.png)

### REMOVE CONFIG
![delete](screenshots/clean.png)

