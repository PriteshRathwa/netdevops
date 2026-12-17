import os
import sys
import xmltodict
from ncclient import manager
from dotenv import load_dotenv
 
HOST = "10.10.20.48"
PORT = 830

load_dotenv()
username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")

if not username or not password:
    sys.exit("Error: Set ROUTER_USER and ROUTER_PASS environment variables first.")

# XML subtree filter targeting the ietf-interfaces YANG model
netconf_filter = """

  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface>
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
    response = m.get_config(source="running", filter=("subtree", netconf_filter))
    data = xmltodict.parse(response.xml)

    interfaces = data["rpc-reply"]["data"]["interfaces"]["interface"]
    # xmltodict returns a dict instead of a list if there is only 1 interface
    if isinstance(interfaces, dict):
        interfaces = [interfaces]

    print(f"Found {len(interfaces)} interfaces:\n")
    for iface in interfaces:
        name = iface.get("name", "unknown")
        desc = iface.get("description", "N/A")
        enabled = iface.get("enabled", "false")

        ipv4 = iface.get("ipv4", {}).get("address", {})
        if isinstance(ipv4, list):
            ip = ipv4[0].get("ip", "unassigned")
        else:
            ip = ipv4.get("ip", "unassigned") if ipv4 else "unassigned"

        print(f"- {name:18} | IP: {ip:15} | Enabled: {enabled:5} | Desc: {desc}")
