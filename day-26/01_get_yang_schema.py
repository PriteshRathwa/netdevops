import os
import sys
from ncclient import manager
from dotenv import load_dotenv
HOST = "10.10.20.48"
PORT = 830
MODULES = [
    "ietf-interfaces",
    "ietf-ip",
    "iana-if-type",
    "ietf-yang-types",
    "ietf-inet-types",
]

load_dotenv()
username = os.getenv("ROUTER_USER")
password = os.getenv("PASS")

if not username or not password:
    sys.exit("Error: Set ROUTER_USER and ROUTER_PASS environment variables first.")

os.makedirs("models", exist_ok=True)

with manager.connect(
    host=HOST,
    port=PORT,
    username=username,
    password=password,
    hostkey_verify=False,
    device_params={"name": "iosxe"},
    timeout=30,
) as m:
    for mod in MODULES:
        print(f"Downloading {mod}.yang ...")
        schema = m.get_schema(mod)
        path = f"models/{mod}.yang"
        with open(path, "w") as f:
            f.write(schema.data)
        print(f"  Saved -> {path}")
