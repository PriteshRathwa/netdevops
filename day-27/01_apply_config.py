import os
import sys
import requests
import urllib3
import yaml
from dotenv import load_dotenv

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

load_dotenv()
username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")
if not username or not password:
    sys.exit("Error: Set ROUTER_USER and ROUTER_PASS environment variables first.")

with open("inventory/interfaces.yaml", "r") as f:
    data = yaml.safe_load(f)

host = data["router"]["host"]
port = data["router"]["port"]
interfaces = data["interfaces"]
#print("host",host,"\nport",port,"\ninterface\n",interfaces)

session = requests.Session()
session.auth = (username, password)
session.verify = False
session.headers.update({
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
})

for iface in interfaces:
    name = iface["name"]
    #print(name)
    url = f"https://{host}:{port}/restconf/data/ietf-interfaces:interfaces/interface={name}"
    #print(iface["description"], iface["type"],iface["enabled"], iface["ip"], iface["netmask"])
    
    payload = {
        "ietf-interfaces:interface": {
            "name": name,
            "description": iface["description"],
            "type": iface["type"],
            "enabled": iface["enabled"],
            "ietf-ip:ipv4": {
                "address": [
                    {
                        "ip": iface["ip"],
                        "netmask": iface["netmask"],
                    }
                ]
            },
        }
    }
    try:
        res = session.put(url, json=payload, timeout=15)
        res.raise_for_status()
        print("\nupdating",name,"\ndescription:",iface["description"], "\ntype:", iface["type"], "\nstatus:", iface["enabled"], "\nip:", iface["ip"], "\nnetmask:", iface["netmask"])
        action = "Created" if res.status_code == 201 else "Updated/In-Sync"   
        print(f"[OK] {name:18} | Status: {res.status_code} ({action}) | IP: {iface['ip']}")
    except requests.exceptions.RequestException as err:
        print(f"[FAIL] {name:18} | Error: {err}")
