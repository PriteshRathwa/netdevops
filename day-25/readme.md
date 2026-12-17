### Day 25 – NETCONF

#### Objective
Interact with a Cisco IOS-XE router using NETCONF over SSH (port 830) with Python's `ncclient` library to inspect server capabilities, filter running configurations via XML subtrees, and perform transactional configuration edits.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| Language | Python |
| NETCONF Client | `ncclient` |
| XML Parser | `xmltodict` |
| Target Device | Cisco Catalyst 8000v (`10.10.20.48:830`) |
| Data Models | `ietf-interfaces`, `ietf-ip` |

#### Practical Exercises
* Opened a stateful NETCONF SSH session (port 830) and inspected the 343 advertised YANG and protocol capabilities (including `writable-running:1.0` and `rollback-on-error:1.0`).
* Retrieved interface configuration from the `running` datastore using an XML subtree filter (`filter=("subtree", ...)`) and parsed the XML reply into Python dictionaries with `xmltodict`.
* Resolved an `ncclient` RPC error (`unknown-element: filter`) by passing the subtree filter as a tuple without redundant outer `<filter>` tags.
* Created `Loopback742` (`10.255.74.2/32`) via `<edit-config>` (`target="running"`) and verified its configuration with a scoped `<get-config>` query.
* Deleted `Loopback742` separately using `operation="delete"` and verified its removal from the `running` datastore.
* Kept credentials out of source code using `ROUTER_USER` and `ROUTER_PASS` environment variables.

#### Python NETCONF Scripts
Scripts located in `day-25/`:
* `01_capabilities.py` – Connects to the router over port 830 and lists session ID and advertised NETCONF/YANG capabilities.
* `02_get_interfaces.py` – Uses an XML subtree filter to retrieve and summarize all configured interfaces.
* `03_create_loopback.py` – Creates `Loopback742` (`10.255.74.2/32`) via `<edit-config>` and verifies it with `<get-config>`.
* `04_delete_loopback.py` – Removes `Loopback742` using `operation="delete"` and confirms it is no longer present.
* `05_patch_loopback.py `(optional) – Demonstrates partial updates using <edit-config> with the default merge operation.

Run:
```bash
python 01_capabilities.py
python 02_get_interfaces.py
python 03_create_loopback.py
python 04_delete_loopback.py
python 05_patch_loopback.py
```

## Screenshots & DEMO

### FULL EXECUTION
![Day 25 EXECUTION ](screenshots/day-25.gif)

### Get device capabilities
![capabilities ](screenshots/capabilities.png)

### Get Interfaces
![Get Interface](screenshots/interfaces.png)

### ADD Interface 
![add interface desc](screenshots/create.png)

### DELETE Inteface
![delete](screenshots/delete.png)

### Patching
![delete](screenshots/merge.png)