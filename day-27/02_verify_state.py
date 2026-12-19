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
session.headers.update({"Accept": "application/yang-data+json"})

print(f"Checking {len(interfaces)} interfaces on {host}...\n")

for iface in interfaces:
    name = iface["name"]
    url = f"https://{host}:{port}/restconf/data/ietf-interfaces:interfaces/interface={name}"

    try:
        res = session.get(url, timeout=15)
        if res.status_code == 404:
            print(f"[MISSING] {name:18} | Not found on router")
            continue
        res.raise_for_status()

        actual = res.json()["ietf-interfaces:interface"]
        if isinstance(actual, list):
            actual = actual[0]
        actual_enabled = actual.get("enabled", False)
        actual_desc = actual.get("description", "")
        ipv4_list = actual.get("ietf-ip:ipv4", {}).get("address", [])
        actual_ip = ipv4_list[0].get("ip", "unassigned") if ipv4_list else "unassigned"
        actual_mask = ipv4_list[0].get("netmask", "") if ipv4_list else ""

        mismatches = []
        if actual_ip != iface["ip"]:
            mismatches.append(f"IP ({actual_ip} != {iface['ip']})")
        if actual_mask != iface["netmask"]:
            mismatches.append(f"mask ({actual_mask} != {iface['netmask']})")
        if actual_enabled != iface["enabled"]:
            mismatches.append(f"enabled ({actual_enabled} != {iface['enabled']})")
        if actual_desc != iface["description"]:
            mismatches.append("description mismatch")

        if mismatches:
            print(f"[DRIFT]   {name:18} | {', '.join(mismatches)}")
        else:
            print(f"[PASS]    {name:18} | IP: {actual_ip:15} | Enabled: {actual_enabled}")

    except requests.exceptions.RequestException as err:
        print(f"[ERROR]   {name:18} | {err}")
