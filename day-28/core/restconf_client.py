import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class RestconfClient:
    def __init__(self, host: str, username: str, password: str, port: int = 443):
        self.base_url = f"https://{host}:{port}/restconf/data"
        self.ops_url = f"https://{host}:{port}/restconf/operations"
        self.session = requests.Session()
        self.session.auth = (username, password)
        self.session.verify = False
        self.session.headers.update({
            "Accept": "application/yang-data+json",
            "Content-Type": "application/yang-data+json",
        })

    # --- 1. Interfaces (ietf-interfaces) ---

    def get_interface(self, name: str) -> dict | None:
        url = f"{self.base_url}/ietf-interfaces:interfaces/interface={name}"
        res = self.session.get(url, timeout=15)
        if res.status_code == 404:
            return None
        res.raise_for_status()
        data = res.json().get("ietf-interfaces:interface")
        return data[0] if isinstance(data, list) else data

    def put_interface(self, iface: dict) -> int:
        name = iface["name"]
        url = f"{self.base_url}/ietf-interfaces:interfaces/interface={name}"
        payload = {
            "ietf-interfaces:interface": {
                "name": name,
                "description": iface["description"],
                "type": iface["type"],
                "enabled": iface["enabled"],
                "ietf-ip:ipv4": {
                    "address": [
                        {"ip": iface["ip"], "netmask": iface["netmask"]}
                    ]
                },
            }
        }
        res = self.session.put(url, json=payload, timeout=15)
        res.raise_for_status()
        return res.status_code

    def delete_or_reset_interface(self, iface: dict) -> tuple[str, int]:
        name = iface["name"]
        url = f"{self.base_url}/ietf-interfaces:interfaces/interface={name}"
        if iface["type"] == "iana-if-type:softwareLoopback":
            res = self.session.delete(url, timeout=15)
            if res.status_code == 404:
                return ("SKIP", 404)
            res.raise_for_status()
            return ("DELETED", res.status_code)

        reset_payload = {
            "ietf-interfaces:interface": {
                "name": name,
                "description": "Network Interface",
                "type": iface["type"],
                "enabled": False,
            }
        }
        res = self.session.put(url, json=reset_payload, timeout=15)
        res.raise_for_status()
        return ("RESET", res.status_code)

    # --- 2. System Baseline (Cisco-IOS-XE-native) ---

    def patch_baseline(self, baseline: dict) -> int:
        url = f"{self.base_url}/Cisco-IOS-XE-native:native"
        payload = {
            "Cisco-IOS-XE-native:native": {
                "ip": {"domain": {"name": baseline["domain_name"]}},
                "banner": {"motd": {"banner": baseline["banner_motd"]}},
            }
        }
        res = self.session.patch(url, json=payload, timeout=15)
        res.raise_for_status()
        return res.status_code

    def get_banner_motd(self) -> str | None:
        url = f"{self.base_url}/Cisco-IOS-XE-native:native/banner/motd"
        res = self.session.get(url, timeout=15)
        if res.status_code == 404:
            return None
        res.raise_for_status()
        return res.json().get("Cisco-IOS-XE-native:motd", {}).get("banner")

    # --- 3. Security Extended ACL (Cisco-IOS-XE-acl) ---

    def put_extended_acl(self, acl: dict) -> int:
        name = acl["name"]
        url = f"{self.base_url}/Cisco-IOS-XE-native:native/ip/access-list/Cisco-IOS-XE-acl:extended={name}"
        seq_rules = []
        for rule in acl["rules"]:
            ace = {"action": rule["action"], "protocol": rule["protocol"]}
            if rule["source"] == "any":
                ace["any"] = [None]
            else:
                ace["ipv4-address"] = rule["source"]
                ace["mask"] = rule["source_wildcard"]

            if rule["destination"] == "any":
                ace["dst-any"] = [None]
            else:
                ace["dest-ipv4-address"] = rule["destination"]
                ace["dest-mask"] = rule["destination_wildcard"]

            if "dst_port" in rule:
                ace["dst-eq"] = rule["dst_port"]

            seq_rules.append({"sequence": str(rule["sequence"]), "ace-rule": ace})

        payload = {
            "Cisco-IOS-XE-acl:extended": {
                "name": name,
                "access-list-seq-rule": seq_rules,
            }
        }
        res = self.session.put(url, json=payload, timeout=15)
        res.raise_for_status()
        return res.status_code

    def get_extended_acl(self, name: str) -> dict | None:
        url = f"{self.base_url}/Cisco-IOS-XE-native:native/ip/access-list/Cisco-IOS-XE-acl:extended={name}"
        res = self.session.get(url, timeout=15)
        if res.status_code == 404:
            return None
        res.raise_for_status()
        data = res.json().get("Cisco-IOS-XE-acl:extended")
        return data[0] if isinstance(data, list) else data

    def delete_extended_acl(self, name: str) -> tuple[str, int]:
        url = f"{self.base_url}/Cisco-IOS-XE-native:native/ip/access-list/Cisco-IOS-XE-acl:extended={name}"
        res = self.session.delete(url, timeout=15)
        if res.status_code == 404:
            return ("SKIP", 404)
        res.raise_for_status()
        return ("DELETED", res.status_code)

    # --- 4. OSPF Routing (Cisco-IOS-XE-ospf) ---

    def patch_ospf_networks(self, ospf_cfg: dict) -> int:
        pid = ospf_cfg["process_id"]
        area = ospf_cfg["area"]
        url = (
            f"{self.base_url}/Cisco-IOS-XE-native:native/router/"
            f"Cisco-IOS-XE-ospf:router-ospf/ospf/process-id={pid}"
        )
        payload = {
            "Cisco-IOS-XE-ospf:process-id": {
                "id": pid,
                "network": [
                    {"ip": n["ip"], "wildcard": n["wildcard"], "area": area}
                    for n in ospf_cfg["advertise_networks"]
                ],
            }
        }
        res = self.session.patch(url, json=payload, timeout=15)
        res.raise_for_status()
        return res.status_code

    # --- 5. Save-Config RPC (cisco-ia:save-config) ---

    def save_config(self) -> int:
        url = f"{self.ops_url}/cisco-ia:save-config"
        res = self.session.post(url, json={}, timeout=20)
        res.raise_for_status()
        return res.status_code

    # --- 6. Live Operational Telemetry ---

    def get_ospf_neighbors(self) -> list[dict]:
        url = f"{self.base_url}/Cisco-IOS-XE-ospf-oper:ospf-oper-data/ospf-state/ospf-instance"
        res = self.session.get(url, timeout=15)
        if res.status_code == 404:
            return []
        res.raise_for_status()

        neighbors = []
        for inst in res.json().get("Cisco-IOS-XE-ospf-oper:ospf-instance", []):
            for area in inst.get("ospf-area", []):
                for iface in area.get("ospf-interface", []):
                    for nbr in iface.get("ospf-neighbor", []):
                        neighbors.append({
                            "interface": iface.get("name"),
                            "neighbor_id": nbr.get("neighbor-id"),
                            "state": nbr.get("state"),
                        })
        return neighbors

    def get_interface_oper(self, name: str) -> dict:
        url = f"{self.base_url}/ietf-interfaces:interfaces-state/interface={name}"
        res = self.session.get(url, timeout=15)
        if res.status_code == 404:
            return {"oper_status": "missing", "in_octets": 0, "out_octets": 0}
        res.raise_for_status()
        data = res.json().get("ietf-interfaces:interface", {})
        if isinstance(data, list):
            data = data[0]
        stats = data.get("statistics", {})
        return {
            "oper_status": data.get("oper-status", "unknown"),
            "in_octets": stats.get("in-octets", 0),
            "out_octets": stats.get("out-octets", 0),
        }

    def get_cpu_usage(self) -> dict:
        base = f"{self.base_url}/Cisco-IOS-XE-process-cpu-oper:cpu-usage/cpu-utilization"
        headers = {**self.session.headers, "Connection": "close"}
        try:
            # Request only the summary counters so IOS-XE skips the large process table
            res = requests.get(
                f"{base}?fields=five-seconds;one-minute",
                auth=self.session.auth,
                verify=self.session.verify,
                headers=headers,
                timeout=15,
            )
            if res.status_code == 400:
                # Fallback: query each leaf directly if ?fields= is rejected
                s5 = requests.get(
                    f"{base}/five-seconds",
                    auth=self.session.auth,
                    verify=self.session.verify,
                    headers=headers,
                    timeout=15,
                )
                m1 = requests.get(
                    f"{base}/one-minute",
                    auth=self.session.auth,
                    verify=self.session.verify,
                    headers=headers,
                    timeout=15,
                )
                s5.raise_for_status()
                m1.raise_for_status()
                return {
                    "5s": f"{s5.json().get('Cisco-IOS-XE-process-cpu-oper:five-seconds', 'N/A')}%",
                    "1m": f"{m1.json().get('Cisco-IOS-XE-process-cpu-oper:one-minute', 'N/A')}%",
                }
            if res.status_code == 404:
                return {"5s": "N/A", "1m": "N/A"}
            res.raise_for_status()
            data = res.json().get("Cisco-IOS-XE-process-cpu-oper:cpu-utilization", {})
            return {
                "5s": f"{data.get('five-seconds', 'N/A')}%",
                "1m": f"{data.get('one-minute', 'N/A')}%",
            }
        except (requests.exceptions.RequestException, ValueError):
            return {"5s": "N/A", "1m": "N/A"}

