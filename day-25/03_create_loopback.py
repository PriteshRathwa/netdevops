import os
import sys
import xmltodict
from ncclient import manager
from dotenv import load_dotenv

HOST = "10.10.20.48"
PORT = 830
IFACE_NAME = "Loopback742"
IFACE_IP = "10.255.74.2"

load_dotenv()
username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")

if not username or not password:
    sys.exit("Error: Set ROUTER_USER and ROUTER_PASS environment variables first.")

# 1. XML payload to CREATE Loopback742
create_payload = f"""
<config>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface>
      <name>{IFACE_NAME}</name>
      <description>Created via Python NETCONF edit-config</description>
      <type xmlns:ianaift="urn:ietf:params:xml:ns:yang:iana-if-type">ianaift:softwareLoopback</type>
      <enabled>true</enabled>
      <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
        <address>
          <ip>{IFACE_IP}</ip>
          <netmask>255.255.255.255</netmask>
        </address>
      </ipv4>
    </interface>
  </interfaces>
</config>
"""

# 2. Subtree filter to VERIFY only Loopback742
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
    # Step A: Create
    create_reply = m.edit_config(target="running", config=create_payload)
    print(f"Create {IFACE_NAME} ok:", create_reply.ok)

    # Step B: Verify
    verify_reply = m.get_config(source="running", filter=("subtree", verify_filter))
    data = xmltodict.parse(verify_reply.xml)
    iface = data["rpc-reply"]["data"]["interfaces"]["interface"]
    print(
        f"Verified: {iface['name']} | "
        f"IP: {iface['ipv4']['address']['ip']} | "
        f"Desc: {iface['description']}"
    )

