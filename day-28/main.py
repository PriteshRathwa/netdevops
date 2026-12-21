import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

import yaml
from dotenv import load_dotenv

from core.netconf_client import NetconfClient
from core.restconf_client import RestconfClient


def load_credentials() -> tuple[str, str]:
    load_dotenv()
    username = os.getenv("ROUTER_USER")
    password = os.getenv("ROUTER_PASS") or os.getenv("PASS")
    if not username or not password:
        sys.exit("Error: Set ROUTER_USER and ROUTER_PASS in day-28/.env first.")
    return username, password


def load_inventory(path: str, device_filter: str | None = None) -> tuple[dict, list[dict]]:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    baseline = data.get("global_baseline", {})
    devices = data.get("devices", [])
    if device_filter:
        devices = [d for d in devices if d["name"].lower() == device_filter.lower()]
        if not devices:
            sys.exit(f"Error: Device '{device_filter}' not found in {path}.")
    return baseline, devices


def cmd_backup(baseline: dict, devices: list[dict], username: str, password: str) -> None:
    print("=== STAGE 1: NETCONF XML BACKUP ===")
    for dev in devices:
        name = dev["name"]
        try:
            client = NetconfClient(
                host=dev["host"],
                username=username,
                password=password,
                port=dev.get("netconf_port", 830),
            )
            out_path = client.backup_running_config(name, backup_dir="backups")
            print(f"[OK]   {name:12} | Saved -> {out_path}")
        except Exception as err:
            print(f"[FAIL] {name:12} | NETCONF backup error: {err}")


def cmd_apply(baseline: dict, devices: list[dict], username: str, password: str) -> None:
    print("=== STAGE 2: MULTI-MODEL RESTCONF DEPLOYMENT ===")
    for dev in devices:
        name = dev["name"]
        print(f"\n[{name}] {dev['host']}:{dev.get('restconf_port', 443)}")
        client = RestconfClient(
            host=dev["host"],
            username=username,
            password=password,
            port=dev.get("restconf_port", 443),
        )

        # 1. System Baseline (Banner + Domain)
        if baseline:
            try:
                status = client.patch_baseline(baseline)
                print(f"  [OK]   {'Baseline (MOTD/DNS)':22} | HTTP {status}")
            except Exception as err:
                print(f"  [FAIL] {'Baseline (MOTD/DNS)':22} | {err}")

        # 2. Extended Security ACL
        if "acl" in baseline:
            acl_name = baseline["acl"]["name"]
            try:
                status = client.put_extended_acl(baseline["acl"])
                print(f"  [OK]   {f'ACL ({acl_name})':22} | HTTP {status}")
            except Exception as err:
                print(f"  [FAIL] {f'ACL ({acl_name})':22} | {err}")

        # 3. Interfaces (ietf-interfaces)
        for iface in dev.get("interfaces", []):
            try:
                status = client.put_interface(iface)
                action = "Created" if status == 201 else "Updated/In-Sync"
                print(
                    f"  [OK]   {iface['name']:22} | HTTP {status} ({action}) | IP: {iface['ip']}"
                )
            except Exception as err:
                print(f"  [FAIL] {iface['name']:22} | {err}")

        # 4. OSPF Network Advertisement
        if "ospf" in dev:
            try:
                status = client.patch_ospf_networks(dev["ospf"])
                print(f"  [OK]   {'OSPF Networks':22} | HTTP {status}")
            except Exception as err:
                print(f"  [FAIL] {'OSPF Networks':22} | {err}")

        # 5. Save Running Config via RESTCONF RPC
        try:
            status = client.save_config()
            print(f"  [OK]   {'Save-Config RPC':22} | HTTP {status} (write memory)")
        except Exception as err:
            print(f"  [FAIL] {'Save-Config RPC':22} | {err}")


def write_markdown_report(report: dict, md_path: Path) -> None:
    lines = [
        "# Day 28 – Multi-Model Network API Compliance & Health Report",
        "",
        f"**Generated:** `{report['timestamp']}`",
        "",
        "## Executive Summary",
        "",
        "| Device | Interfaces | Baseline MOTD | Security ACL | OSPF Neighbors (FULL) | CPU (5s / 1m) | Overall |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    for name, d in report["devices"].items():
        ifaces_ok = all(i["status"] == "COMPLIANT" for i in d["interfaces"])
        iface_str = "PASS" if ifaces_ok else "DRIFT/MISSING"
        motd_str = d["baseline_motd"]
        acl_str = d["acl_status"]
        ospf_str = f"{d['ospf_full_count']}/{d['expected_ospf_neighbors']}"
        ospf_ok = d["ospf_full_count"] >= d["expected_ospf_neighbors"]
        cpu_str = f"{d['cpu']['5s']} / {d['cpu']['1m']}"
        overall = "PASS" if (ifaces_ok and motd_str == "COMPLIANT" and acl_str == "COMPLIANT" and ospf_ok) else "ATTENTION"

        lines.append(
            f"| **{name}** | {iface_str} | {motd_str} | {acl_str} | {ospf_str} | {cpu_str} | **{overall}** |"
        )

    lines.extend(["", "## Per-Device Telemetry & Interface Details", ""])
    for name, d in report["devices"].items():
        lines.append(f"### {name}")
        lines.append("")
        lines.append("| Interface | Config Status | Oper Status | In Octets | Out Octets | Notes |")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
        for iface in d["interfaces"]:
            notes = "; ".join(iface["diffs"]) if iface["diffs"] else "In sync"
            oper = iface.get("oper", {})
            lines.append(
                f"| `{iface['interface']}` | {iface['status']} | {oper.get('oper_status', 'N/A')} | "
                f"{oper.get('in_octets', 0)} | {oper.get('out_octets', 0)} | {notes} |"
            )
        lines.append("")

    md_path.write_text("\n".join(lines), encoding="utf-8")


def cmd_audit(baseline: dict, devices: list[dict], username: str, password: str) -> None:
    print("=== STAGE 3: COMPLIANCE AUDIT & LIVE TELEMETRY ===")
    report = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "devices": {},
    }

    for dev in devices:
        name = dev["name"]
        print(f"\n[{name}] {dev['host']}:{dev.get('restconf_port', 443)}")
        client = RestconfClient(
            host=dev["host"],
            username=username,
            password=password,
            port=dev.get("restconf_port", 443),
        )

        # 1. Interface Compliance + Operational State
        iface_results = []
        for iface in dev.get("interfaces", []):
            iface_name = iface["name"]
            try:
                actual = client.get_interface(iface_name)
                oper = client.get_interface_oper(iface_name)
                if actual is None:
                    print(f"  [MISSING]   {iface_name:18} | Not present on device")
                    iface_results.append(
                        {"interface": iface_name, "status": "MISSING", "diffs": [], "oper": oper}
                    )
                    continue

                diffs = []
                if actual.get("description", "") != iface["description"]:
                    diffs.append("description mismatch")
                if actual.get("enabled", False) != iface["enabled"]:
                    diffs.append("enabled mismatch")
                ipv4 = actual.get("ietf-ip:ipv4", {}).get("address", [])
                actual_ip = ipv4[0].get("ip") if ipv4 else None
                actual_mask = ipv4[0].get("netmask") if ipv4 else None
                if actual_ip != iface["ip"] or actual_mask != iface["netmask"]:
                    diffs.append(f"ip {actual_ip}/{actual_mask} != {iface['ip']}/{iface['netmask']}")

                status_tag = "COMPLIANT" if not diffs else "DRIFT"
                print(
                    f"  [{status_tag:9}] {iface_name:18} | IP: {actual_ip} | Oper: {oper['oper_status']}"
                )
                iface_results.append(
                    {"interface": iface_name, "status": status_tag, "diffs": diffs, "oper": oper}
                )
            except Exception as err:
                print(f"  [ERROR]     {iface_name:18} | {err}")
                iface_results.append(
                    {"interface": iface_name, "status": "ERROR", "diffs": [str(err)], "oper": {}}
                )

        # 2. Baseline MOTD Check
        try:
            live_motd = (client.get_banner_motd() or "").strip()
            expected_motd = baseline.get("banner_motd", "").strip()
            motd_status = "COMPLIANT" if expected_motd in live_motd else "DRIFT"
        except Exception:
            motd_status = "ERROR"
        print(f"  [{motd_status:9}] {'Baseline MOTD':18}")

        # 3. Extended ACL Check
        acl_name = baseline.get("acl", {}).get("name")
        try:
            live_acl = client.get_extended_acl(acl_name) if acl_name else None
            acl_status = "COMPLIANT" if live_acl else "MISSING"
        except Exception:
            acl_status = "ERROR"
        print(f"  [{acl_status:9}] {f'ACL ({acl_name})':18}")

        # 4. Live OSPF Telemetry & CPU
        try:
            neighbors = client.get_ospf_neighbors()
            full_count = sum(1 for n in neighbors if "full" in str(n.get("state", "")).lower())
        except Exception:
            neighbors, full_count = [], 0

        expected_nbrs = dev.get("expected_ospf_neighbors", 0)
        cpu = client.get_cpu_usage()
        print(
            f"  [TELEMETRY] OSPF FULL: {full_count}/{expected_nbrs} | CPU 5s/1m: {cpu['5s']} / {cpu['1m']}"
        )

        report["devices"][name] = {
            "interfaces": iface_results,
            "baseline_motd": motd_status,
            "acl_status": acl_status,
            "ospf_neighbors": neighbors,
            "ospf_full_count": full_count,
            "expected_ospf_neighbors": expected_nbrs,
            "cpu": cpu,
        }

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    Path("reports").mkdir(parents=True, exist_ok=True)
    json_path = Path("reports") / f"compliance_report_{timestamp}.json"
    md_path = Path("reports") / f"compliance_report_{timestamp}.md"

    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    write_markdown_report(report, md_path)

    print(f"\nJSON report saved     -> {json_path}")
    print(f"Markdown report saved -> {md_path}")


def cmd_cleanup(baseline: dict, devices: list[dict], username: str, password: str) -> None:
    print("=== STAGE 4: RESTCONF CLEANUP & RESET ===")
    acl_name = baseline.get("acl", {}).get("name")
    for dev in devices:
        name = dev["name"]
        print(f"\n[{name}] {dev['host']}:{dev.get('restconf_port', 443)}")
        client = RestconfClient(
            host=dev["host"],
            username=username,
            password=password,
            port=dev.get("restconf_port", 443),
        )
        for iface in dev.get("interfaces", []):
            try:
                action, status = client.delete_or_reset_interface(iface)
                print(f"  [{action:7}] {iface['name']:18} | HTTP {status}")
            except Exception as err:
                print(f"  [FAIL]    {iface['name']:18} | {err}")

        if acl_name:
            try:
                action, status = client.delete_extended_acl(acl_name)
                print(f"  [{action:7}] {f'ACL ({acl_name})':18} | HTTP {status}")
            except Exception as err:
                print(f"  [FAIL]    {f'ACL ({acl_name})':18} | {err}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Day 28 Multi-Model Network API Automation Toolkit (NETCONF + RESTCONF)"
    )
    parser.add_argument(
        "action",
        choices=["backup", "apply", "audit", "cleanup"],
        help="Workflow stage to execute",
    )
    parser.add_argument(
        "-i",
        "--inventory",
        default="inventory/desired_state.yaml",
        help="Path to YAML desired-state inventory",
    )
    parser.add_argument(
        "-d",
        "--device",
        default=None,
        help="Optional single device name to target (e.g., CSW-A)",
    )
    args = parser.parse_args()

    username, password = load_credentials()
    baseline, devices = load_inventory(args.inventory, args.device)

    dispatch = {
        "backup": cmd_backup,
        "apply": cmd_apply,
        "audit": cmd_audit,
        "cleanup": cmd_cleanup,
    }
    dispatch[args.action](baseline, devices, username, password)


if __name__ == "__main__":
    main()
