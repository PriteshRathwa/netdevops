from datetime import datetime
from pathlib import Path
from xml.dom import minidom
from ncclient import manager


class NetconfClient:
    def __init__(self, host: str, username: str, password: str, port: int = 830):
        self.conn_params = {
            "host": host,
            "port": port,
            "username": username,
            "password": password,
            "hostkey_verify": False,
            "device_params": {"name": "iosxe"},
            "timeout": 20,
        }

    def backup_running_config(self, device_name: str, backup_dir: str = "backups") -> Path:
        """Pulls full running-config datastore via NETCONF and saves pretty XML."""
        with manager.connect(**self.conn_params) as m:
            reply = m.get_config(source="running")
            pretty_xml = minidom.parseString(reply.xml).toprettyxml(indent="  ")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = Path(backup_dir) / f"{device_name}_running_{timestamp}.xml"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(pretty_xml, encoding="utf-8")
        return out_path
