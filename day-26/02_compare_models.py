import os
import sys
import xml.dom.minidom
from ncclient import manager
from ncclient.operations.rpc import RPCError
from dotenv import load_dotenv
HOST = "10.10.20.48"
PORT = 830

load_dotenv()
username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")

if not username or not password:
    sys.exit("Error: Set ROUTER_USER and ROUTER_PASS environment variables first.")

# Three different YANG models querying the exact same interface: GigabitEthernet1
FILTERS = {
    "1. IETF (ietf-interfaces)": """
        <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
          <interface>
            <name>GigabitEthernet1</name>
          </interface>
        </interfaces>
    """,
    "2. OpenConfig (openconfig-interfaces)": """
        <interfaces xmlns="http://openconfig.net/yang/interfaces">
          <interface>
            <name>GigabitEthernet1</name>
          </interface>
        </interfaces>
    """,
    "3. Cisco Native (Cisco-IOS-XE-native)": """
        <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
          <interface>
            <GigabitEthernet>
              <name>1</name>
            </GigabitEthernet>
          </interface>
        </native>
    """,
}

def pretty_xml(raw_xml: str) -> str:
    dom = xml.dom.minidom.parseString(raw_xml)
    lines = [line for line in dom.toprettyxml(indent="  ").splitlines() if line.strip()]
    return "\n".join(lines[1:])  # Skip <?xml ...?> header

with manager.connect(
    host=HOST,
    port=PORT,
    username=username,
    password=password,
    hostkey_verify=False,
    device_params={"name": "iosxe"},
    timeout=30,
) as m:
    for label, xml_filter in FILTERS.items():
        print(f"\n{'=' * 60}\n{label}\n{'=' * 60}")
        try:
            reply = m.get_config(source="running", filter=("subtree", xml_filter))
            print(pretty_xml(reply.xml))
        except RPCError as err:
            print(f"RPCError: {err}")
