#!/usr/bin/env python3
import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone

HEADERS = {"Accept": "application/json", "User-Agent": "THREATBRIEF-MSRC-Sync/1.0"}
UPDATES_URL = "https://api.msrc.microsoft.com/cvrf/v3.0/updates"
CVRF_URL = "https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/{}"

def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode("utf-8"))

def parse_iso(dt_str):
    if not dt_str:
        return None
    return datetime.fromisoformat(dt_str.replace("Z", "+00:00"))

def main():
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=60)

    updates_data = fetch_json(UPDATES_URL).get("value", [])
    recent_releases = []
    for u in updates_data:
        rel_dt = parse_iso(u.get("InitialReleaseDate") or u.get("CurrentReleaseDate"))
        if rel_dt and rel_dt >= cutoff:
            recent_releases.append((rel_dt, u["ID"]))

    # Sort newest first; fallback to latest 2 releases if API dates shift
    recent_releases.sort(reverse=True)
    if not recent_releases:
        recent_releases = [(now, u["ID"]) for u in updates_data[:2]]

    release_ids = [r[1] for r in recent_releases]
    print(f"Fetching MSRC releases within last 60 days: {release_ids}")

    cve_map = {}
    for rel_dt, rel_id in recent_releases:
        cvrf = fetch_json(CVRF_URL.format(rel_id))

        # Map ProductIDs to Windows 11 and Windows Server
        win11_ids = set()
        server_ids = set()
        for prod in cvrf.get("ProductTree", {}).get("FullProductName", []):
            pid = prod.get("ProductID", "")
            name = (prod.get("Value") or "").lower()
            if "windows 11" in name:
                win11_ids.add(pid)
            if "windows server" in name:
                server_ids.add(pid)

        for v in cvrf.get("Vulnerability", []):
            cve = v.get("CVE")
            if not cve:
                continue

            # Determine affected OS
            affected_pids = set()
            for ps in v.get("ProductStatuses", []):
                if ps.get("Type") == 3:  # Known Affected
                    affected_pids.update(ps.get("ProductID", []))

            has_w11 = bool(affected_pids & win11_ids)
            has_srv = bool(affected_pids & server_ids)
            if not (has_w11 or has_srv):
                continue

            target_os = "Win 11 / Server" if (has_w11 and has_srv) else ("Windows 11" if has_w11 else "Windows Server")

            # Extract Severity & Exploitation status from Threats
            severity = "Medium"
            exploited = False
            for t in v.get("Threats", []):
                desc = (t.get("Description", {}).get("Value") or "")
                if t.get("Type") == 3:  # Severity
                    if "Critical" in desc:
                        severity = "Critical"
                    elif "Important" in desc and severity != "Critical":
                        severity = "High"
                if t.get("Type") == 1 and "Exploited:Yes" in desc:
                    exploited = True

            # Extract highest CVSS v3 BaseScore
            max_cvss = 0.0
            for cs in v.get("CVSSScoreSets", []):
                score = cs.get("BaseScore")
                if isinstance(score, (int, float)) and score > max_cvss:
                    max_cvss = float(score)

            title = (v.get("Title", {}).get("Value") or "Windows Security Vulnerability").strip()
            tags = []
            if exploited:
                tags.append("EXPLOITED")
            if max_cvss > 0:
                tags.append(f"CVSS {max_cvss:.1f}")
            component = f"{title} ({' | '.join(tags)})" if tags else title

            remediation = f"Apply {rel_id} Patch Tuesday cumulative security update for {target_os}."
            if exploited:
                remediation = f"PRIORITY ZERO-DAY: {remediation} Monitor endpoints for active exploitation."

            sev_rank = {"Critical": 3, "High": 2, "Medium": 1}.get(severity, 0)
            entry = {
                "sort_key": (1 if exploited else 0, sev_rank, max_cvss, rel_dt.isoformat()),
                "row": [cve, target_os, component, severity, remediation]
            }

            # Keep highest-priority record if a CVE spans multiple releases
            if cve not in cve_map or entry["sort_key"] > cve_map[cve]["sort_key"]:
                cve_map[cve] = entry

    ranked = sorted(cve_map.values(), key=lambda x: x["sort_key"], reverse=True)[:50]
    output = {
        "last_updated": now.strftime("%B %d, %Y"),
        "releases": release_ids,
        "count": len(ranked),
        "items": [x["row"] for x in ranked]
    }

    os.makedirs("_data", exist_ok=True)
    with open("_data/win_top50.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
    print(f"SUCCESS: Wrote {len(ranked)} vulnerabilities to _data/win_top50.json")

if __name__ == "__main__":
    main()
