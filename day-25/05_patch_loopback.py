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

# Only include <name> (key) and <description> (field to patch)
# Default operation is "merge", so IP/netmask remain untouched
patch_payload = f"""
<config>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface>
      <name>{IFACE_NAME}</name>
      <description>Updated description via Python NETCONF edit-config (merge)</description>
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
  patch_reply = m.edit_config(target="running", config=patch_payload)
  print(f"Patch {IFACE_NAME} ok:", patch_reply.ok)

  verify_reply = m.get_config(
      source="running", filter=("subtree", verify_filter)
  )
  data = xmltodict.parse(verify_reply.xml)
  iface = data["rpc-reply"]["data"]["interfaces"]["interface"]
  print(
      f"Verified: {iface['name']} | "
      f"IP: {iface['ipv4']['address']['ip']} | "
      f"Desc: {iface['description']}"
  )
