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
})

# 1. Send DELETE request to remove Loopback742
del_res = session.delete(URL, timeout=15)
print("DELETE Status Code:", del_res.status_code)  # 204 No Content
del_res.raise_for_status()

# 2. Verify removal with GET (expecting 404 Not Found)
verify_res = session.get(URL, timeout=15)
print("Verify GET Status Code:", verify_res.status_code)

if verify_res.status_code == 404:
    print(f"Confirmed: {IFACE_NAME} has been removed from the router.")
else:
    print("Unexpected response:", verify_res.text)
