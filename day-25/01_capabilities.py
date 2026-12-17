import os
import sys
from ncclient import manager
from dotenv import load_dotenv

HOST = "10.10.20.48"
PORT = 830

load_dotenv()

username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")

if not username or not password:
    sys.exit("Error: Set ROUTER_USER and ROUTER_PASS environment variables first.")

with manager.connect(
    host=HOST,
    port=PORT,
    username=username,
    password=password,
    hostkey_verify=False,
    device_params={"name": "iosxe"},
    timeout=15,
) as m:
    print(f"Connected to {HOST} | Session ID: {m.session_id}")
    print(f"Total capabilities advertised: {len(m.server_capabilities)}\n")

    print("Sample YANG capabilities:")
    for cap in list(m.server_capabilities)[:10]:
        print(" -", cap)
