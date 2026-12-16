import json
import os
import sys
import requests
import urllib3
from dotenv import load_dotenv
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

HOST = "devnetsandboxiosxec8k.cisco.com"
IFACE_NAME = "Loopback742"
URL = f"https://{HOST}/restconf/data/ietf-interfaces:interfaces/interface={IFACE_NAME}"

load_dotenv()
username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")

if not username or not password:
    sys.exit("Error: Set ROUTER_USER and ROUTER_PASS environment variables first.")

session = requests.Session()
session.auth = (username, password)
session.verify = False
session.headers.update({
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
})

# 1. Build the interface payload matching the ietf-interfaces YANG structure
loopback_payload = {
    "ietf-interfaces:interface": {
        "name": IFACE_NAME,
        "description": "Created via Python RESTCONF PUT",
        "type": "iana-if-type:softwareLoopback",
        "enabled": True,
        "ietf-ip:ipv4": {
            "address": [
                {
                    "ip": "10.255.74.2",
                    "netmask": "255.255.255.255",
                }
            ]
        },
    }
}

# 2. Send PUT request to create the interface
put_res = session.put(URL, json=loopback_payload, timeout=15)
print("PUT Status Code:", put_res.status_code)  # 201 Created or 204 No Content
put_res.raise_for_status()

# 3. Verify by reading the newly created interface back with GET
get_res = session.get(URL, timeout=15)
get_res.raise_for_status()
print("\nVerified Interface Config:")
print(json.dumps(get_res.json(), indent=2))