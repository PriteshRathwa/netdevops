import os
import sys
import requests
import urllib3
import yaml
from dotenv import load_dotenv

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

load_dotenv()
username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")
if not username or not password:
    sys.exit("Error: Set ROUTER_USER and PASS in your .env file first.")

with open("inventory/interfaces.yaml", "r") as f:
    data = yaml.safe_load(f)

host = data["router"]["host"]
port = data["router"]["port"]
interfaces = data["interfaces"]

session = requests.Session()
session.auth = (username, password)
session.verify = False
session.headers.update({
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
})

print(f"Updating descriptions on {host} via RESTCONF PATCH...\n")

for iface in interfaces:
    name = iface["name"]
    url = f"https://{host}:{port}/restconf/data/ietf-interfaces:interfaces/interface={name}"

    patch_payload = {
        "ietf-interfaces:interface": {
            "name": name,
            "description": f"{iface['description']} [UPDATED]",
        }
    }

    try:
        res = session.patch(url, json=patch_payload, timeout=15)
        res.raise_for_status()

        # Verify that description changed while IP stayed intact
        verify = session.get(url, timeout=15)
        verify.raise_for_status()
        actual = verify.json()["ietf-interfaces:interface"]
        if isinstance(actual, list):
            actual = actual[0]

        ipv4_list = actual.get("ietf-ip:ipv4", {}).get("address", [])
        actual_ip = ipv4_list[0].get("ip", "unassigned") if ipv4_list else "unassigned"
        print(
            f"[UPDATED] {name:18} | Status: {res.status_code} | "
            f"IP: {actual_ip:15} | Desc: {actual.get('description', '')}"
        )

    except requests.exceptions.RequestException as err:
        print(f"[FAIL]    {name:18} | Error: {err}")
