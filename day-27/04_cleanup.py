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

print(f"Cleaning up {len(interfaces)} interfaces on {host}...\n")

for iface in interfaces:
    name = iface["name"]
    iface_type = iface["type"]
    url = f"https://{host}:{port}/restconf/data/ietf-interfaces:interfaces/interface={name}"

    try:
        if iface_type == "iana-if-type:softwareLoopback":
            res = session.delete(url, timeout=15)
            if res.status_code == 404:
                print(f"[SKIP]    {name:18} | Already removed")
                continue
            res.raise_for_status()
            print(f"[DELETED] {name:18} | Status: {res.status_code}")
        else:
            # Physical interfaces cannot be deleted; reset to original admin-down state
            reset_payload = {
                "ietf-interfaces:interface": {
                    "name": name,
                    "description": "Network Interface",
                    "type": iface_type,
                    "enabled": False,
                }
            }
            res = session.put(url, json=reset_payload, timeout=15)
            res.raise_for_status()
            print(f"[RESET]   {name:18} | Status: {res.status_code} (admin down, IP cleared)")

    except requests.exceptions.RequestException as err:
        print(f"[FAIL]    {name:18} | Error: {err}")
