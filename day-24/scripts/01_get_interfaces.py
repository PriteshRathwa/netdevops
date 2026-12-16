import json
import requests
import urllib3
import os
from dotenv import load_dotenv

# Hide SSL warnings for the lab router's self-signed certificate
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

HOST = "devnetsandboxiosxec8k.cisco.com"
URL = f"https://{HOST}/restconf/data/ietf-interfaces:interfaces"

load_dotenv()
user = os.getenv("ROUTER_USER")
password = os.getenv("PASS")


session = requests.Session()
session.auth = (user, password)

session.verify = False
session.headers.update({
    "Accept": "application/yang-data+json",
})

# 1. Send GET request to the router
response = session.get(URL, timeout=15)
print("Status Code:", response.status_code)
response.raise_for_status()

# 2. Parse JSON reply into a Python dictionary
data = response.json()
interfaces = data["ietf-interfaces:interfaces"]["interface"]

# 3. Print a clean summary of each interface
print(f"\nFound {len(interfaces)} interfaces:\n")
for iface in interfaces:
    name = iface.get("name", "unknown")
    desc = iface.get("description", "N/A")
    enabled = iface.get("enabled", False)

    # Safely dig into nested IPv4 addresses (some interfaces have none)
    ipv4_list = iface.get("ietf-ip:ipv4", {}).get("address", [])
    ip = ipv4_list[0].get("ip", "unassigned") if ipv4_list else "unassigned"

    print(f"- {name:18} | IP: {ip:15} | Enabled: {str(enabled):5} | Desc: {desc}")

# 4. Save the raw JSON snapshot to disk
with open("interfaces.json", "w") as f:
    json.dump(interfaces, f, indent=2)

print("\nSaved raw interface data to ./interfaces.json")

