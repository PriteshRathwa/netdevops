### Day 24 – RESTCONF

#### Objective
Automate network device configuration and operational state retrieval over HTTPS using RESTCONF (RFC 8040), YANG-modeled JSON payloads (`application/yang-data+json`), and Python `requests.Session()`.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| Language | Python |
| HTTP Client | Requests (`requests.Session`) |
| Protocol | RESTCONF (RFC 8040) over HTTPS (`443`) |
| Data Format | JSON (`application/yang-data+json`) |
| Target Device | Cisco Catalyst 8000v Always-On Sandbox (`IOS-XE`) |

#### Practical Exercises
* Verified RESTCONF reachability and HTTP Basic Authentication against the Cisco Catalyst 8000v sandbox using `curl`.
* Secured device credentials via environment variables (`ROUTER_USER`, `ROUTER_PASS`) using `os.getenv()` instead of hardcoding secrets in source files.
* Executed `GET` requests against `/restconf/data/ietf-interfaces:interfaces` to parse interface names, IPv4 addresses, operational status, and export raw state to `interfaces.json`.
* Created `Loopback742` (`10.255.74.2/32`) via `PUT` (`201 Created`) using the `ietf-interfaces` YANG JSON structure.
* Updated only `Loopback742`'s description via `PATCH` (`204 No Content`) while preserving its IPv4 configuration.
* Removed `Loopback742` via `DELETE` (`204 No Content`) and verified deletion with a follow-up `GET` (`404 Not Found`).

#### Python RESTCONF Scripts
Scripts located in `day-24/scripts/`:
* `01_get_interfaces.py` – Retrieves all interfaces via `GET`, prints a formatted summary, and saves raw JSON to `interfaces.json`.
* `02_create_loopback.py` – Creates `Loopback742` via `PUT` and verifies the new interface config with `GET`.
* `03_patch_loopback.py` – Partially updates `Loopback742`'s description via `PATCH` without overwriting its IP address.
* `04_delete_loopback.py` – Deletes `Loopback742` via `DELETE` and confirms `404 Not Found`.

Load credentials and run:
```bash
python scripts/01_get_interfaces.py
python scripts/02_create_loopback.py
python scripts/03_patch_loopback.py
python scripts/04_delete_loopback.py
```

## Screenshots & DEMO

### FULL EXECUTION
![Day 24 EXECUTION ](screenshots/day-24.gif)

### GET Interface(GET)
![Day 24 GET interface ](screenshots/01get.png)

### create interface(UPDATE)
![Day 24 create interface](screenshots/02create.png)

### ADD Interface Description(PATCH)
![Day 24 add interface desc](screenshots/03patch.png)

### DELETE Inteface(DELETE)
![Day 24 delete description](screenshots/04delete.png)