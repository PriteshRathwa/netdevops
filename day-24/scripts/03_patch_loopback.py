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

# 1. Partial payload: include ONLY the key and the field being modified
patch_payload = {
    "ietf-interfaces:interface": {
        "name": IFACE_NAME,
        "description": "Updated description via Python RESTCONF PATCH",
    }
}

# 2. Send PATCH request (returns 204 No Content with an empty body)
patch_res = session.patch(URL, json=patch_payload, timeout=15)
print("PATCH Status Code:", patch_res.status_code)
patch_res.raise_for_status()


# 3. Verify with GET that description updated while IPv4 stayed intact
get_res = session.get(URL, timeout=15)
get_res.raise_for_status()
print("\nVerified Updated Interface:")
print(json.dumps(get_res.json(), indent=2))