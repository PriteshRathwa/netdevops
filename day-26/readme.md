### Day 26 – YANG Data Models

#### Objective
Understand YANG data modeling (RFC 7950) as the schema layer behind NETCONF and RESTCONF, retrieve live YANG schemas from Cisco IOS-XE, compare vendor-native vs. standard models, and author/validate a custom YANG module with `pyang`.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| Language | Python |
| NETCONF Client | `ncclient` |
| YANG Toolchain | `pyang` |
| Target Device | Cisco Catalyst 8000v (`10.10.20.48:830`) |
| Data Models | `ietf-interfaces`, `ietf-ip`, `openconfig-interfaces`, `Cisco-IOS-XE-native`, `netdevops-router` |

#### Practical Exercises
* Downloaded live YANG schemas (`ietf-interfaces`, `ietf-ip`, `iana-if-type`, `ietf-yang-types`, `ietf-inet-types`) directly from Cisco IOS-XE using the NETCONF `<get-schema>` RPC.
* Rendered YANG tree diagrams with `pyang -f tree` and mapped tree symbols (`+--rw`, `+--ro`, `*`, `[key]`, `?`, `augment`, `choice/case`) to RESTCONF/NETCONF payloads.
* Queried the same interface (`GigabitEthernet1`) across three model families—**IETF**, **OpenConfig**, and **Cisco Native**—to compare hierarchy, naming, and exposed parameters.
* Authored a custom YANG 1.1 module (`models/netdevops-router.yang`) importing `ietf-inet-types`, with typed leaves, a keyed `loopback` list, and a read-only `oper-state` container.
* Validated the custom module with `pyang --strict`, visualized its tree, and generated a sample NETCONF XML payload using `sample-xml-skeleton`.

#### Scripts & YANG Models
Files located in `day-26/`:
* `01_get_yang_schema.py` – Pulls live `.yang` schemas from IOS-XE via NETCONF `<get-schema>` into `models/`.
* `02_compare_models.py` – Queries `GigabitEthernet1` using IETF, OpenConfig, and Cisco Native subtree filters side-by-side.
* `models/netdevops-router.yang` – Custom YANG 1.1 model defining a router profile, loopbacks, and operational state.

Run:
```bash
python 01_get_yang_schema.py
pyang -p models -f tree models/ietf-ip.yang
python 02_compare_models.py
pyang -p models --strict models/netdevops-router.yang
pyang -p models -f tree models/netdevops-router.yang
pyang -p models -f sample-xml-skeleton models/netdevops-router.yang
```

#### Key Concepts Learned
Separation of data model (YANG) from transport/encoding (NETCONF/XML and RESTCONF/JSON)
Native (vendor-specific) vs. IETF vs. OpenConfig YANG models and their trade-offs
Core YANG nodes: module, container, list (with key), leaf, augment, choice/case, and config true (rw) vs. config false (ro)
Reading pyang tree diagrams to discover valid API paths, namespaces, and data types
Authoring, validating (--strict), and generating sample XML skeletons from YANG models
Screenshots

1. Live YANG Schema Download (<get-schema>) & ietf-ip Tree
2. Side-by-Side Comparison: IETF vs. OpenConfig vs. Cisco Native
3. Custom netdevops-router.yang Validation, Tree & Sample XML

#### Outcome

Gained hands-on experience inspecting live router YANG schemas, comparing multi-vendor vs. native data models, and validating custom YANG models with pyang.


## Screenshots


### GET YANG SCHEMAS
![capabilities ](screenshots/get_yang_schemas.png)

### COMPARE SCHEMAS
![Get Interface](screenshots/compare.png)

### Custom netdevops-router.yang Validation, Tree & Sample XML
![add interface desc](screenshots/Custom.png)

