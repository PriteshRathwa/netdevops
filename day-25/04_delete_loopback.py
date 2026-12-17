import os
import sys
import xmltodict
from ncclient import manager
from dotenv import load_dotenv

HOST = "10.10.20.48"
PORT = 830
IFACE_NAME = "Loopback742"

load_dotenv()
username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")

if not username or not password:
    sys.exit("Error: Set ROUTER_USER and ROUTER_PASS environment variables first.")

delete_payload = f"""
<config>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface operation="delete">
      <name>{IFACE_NAME}</name>
    </interface>
  </interfaces>
</config>
"""

verify_filter = f"""
<interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
  <interface>
    <name>{IFACE_NAME}</name>
  </interface>
</interfaces>
"""

with manager.connect(
    host=HOST,
    port=PORT,
    username=username,
    password=password,
    hostkey_verify=False,
    device_params={"name": "iosxe"},
    timeout=15,
) as m:
    delete_reply = m.edit_config(target="running", config=delete_payload)
    print(f"Delete {IFACE_NAME} ok:", delete_reply.ok)

    verify_reply = m.get_config(source="running", filter=("subtree", verify_filter))
    data = xmltodict.parse(verify_reply.xml)
    if data["rpc-reply"].get("data") is None:
        print(f"Confirmed: {IFACE_NAME} has been removed from running config.")
    else:
        print(f"Warning: {IFACE_NAME} still present.")
