#!/usr/bin/env python3
import html
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
}
CISA_KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
RSS_FEEDS = [
    ("The Hacker News", "https://feeds.feedburner.com/TheHackersNews"),
    ("SecurityWeek", "https://www.securityweek.com/feed/"),
    ("Dark Reading", "https://www.darkreading.com/rss.xml"),
    ("Krebs on Security", "https://krebsonsecurity.com/feed/"),
    ("SANS ISC", "https://isc.sans.edu/rssfeed_full.xml"),
]
MAX_ARTICLES = 4

def fetch_text(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8", errors="replace")

def clean_html(raw):
    text = re.sub(r"<[^>]+>", " ", raw or "")
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()

def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:65].rstrip("-")

def classify(text):
    t = text.lower()
    cats = []
    if any(k in t for k in ["ransomware", "extortion", "lockbit", "blackcat", "clop", "akira", "anubis"]):
        cats.append("ransomware")
    if any(k in t for k in ["cloud", "aws", "azure", "entra", "m365", "microsoft 365", "saas", "okta", "snowflake"]):
        cats.append("cloud")
    if any(k in t for k in ["ai ", "artificial intelligence", "llm", "chatgpt", "copilot", "prompt injection", "deepfake"]):
        cats.append("ai-cybersecurity")
    if any(k in t for k in ["cve-", "zero-day", "0-day", "vulnerability", "rce", "patch", "flaw", "exploit"]):
        cats.append("vulnerabilities")
    return cats[:2] if cats else ["vulnerabilities"]

def get_existing_slugs():
    existing = set()
    if os.path.isdir("_posts"):
        for fname in os.listdir("_posts"):
            if fname.endswith(".md") and len(fname) > 11:
                existing.add(fname[11:-3])
    return existing

def build_articles():
    candidates = []

    # 1. Pull latest CISA KEV additions
    try:
        kev = json.loads(fetch_text(CISA_KEV_URL))
        vulns = sorted(kev.get("vulnerabilities", []), key=lambda x: x.get("dateAdded", ""), reverse=True)
        for v in vulns[:3]:
            cve = v.get("cveID", "CVE")
            vendor = v.get("vendorProject", "")
            product = v.get("product", "")
            title = f"CISA KEV Alert: {cve} ({vendor} {product})".strip()
            body = (
                f"## Executive Summary\n\n"
                f"CISA has added **{cve}** affecting **{vendor} {product}** to the Known Exploited Vulnerabilities (KEV) catalog on **{v.get('dateAdded', 'recent date')}**.\n\n"
                f"## Vulnerability Details\n\n"
                f"* **Vulnerability Name:** {v.get('vulnerabilityName', 'N/A')}\n"
                f"* **Description:** {v.get('shortDescription', 'N/A')}\n"
                f"* **Known Ransomware Use:** {v.get('knownRansomwareCampaignUse', 'Unknown')}\n"
                f"* **Federal Remediation Due Date:** {v.get('dueDate', 'N/A')}\n\n"
                f"## Recommended Action\n\n"
                f"{v.get('requiredAction', 'Apply vendor mitigations or patches immediately.')}\n\n"
                f"## References\n\n"
                f"* [NIST NVD Entry for {cve}](https://nvd.nist.gov/vuln/detail/{cve})\n"
                f"* [CISA KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)\n"
            )
            candidates.append({
                "title": title,
                "slug": slugify(f"cisa-kev-{cve}-{vendor}-{product}"),
                "categories": ["cisa-kev", "vulnerabilities"],
                "body": body,
            })
    except Exception as e:
        print(f"WARN: CISA KEV fetch skipped ({e})")

    # 2. Pull latest cybersecurity news across 5 RSS feeds
    for source_name, feed_url in RSS_FEEDS:
        try:
            root = ET.fromstring(fetch_text(feed_url))
            items = root.findall(".//item")[:15]
            for item in items:
                title = clean_html(item.findtext("title", ""))
                link = (item.findtext("link") or "").strip()
                desc = clean_html(item.findtext("description", ""))
                if not title or not link:
                    continue
                cats = classify(f"{title} {desc}")
                summary = desc[:500] + ("..." if len(desc) > 500 else "")
                body = (
                    f"## Threat Summary\n\n"
                    f"{summary or 'New cybersecurity reporting published by ' + source_name + '.'}\n\n"
                    f"## Defender Takeaways\n\n"
                    f"* Review exposure across affected platforms, endpoints, or identity providers.\n"
                    f"* Hunt for associated indicators and verify patching/MFA enforcement.\n"
                    f"* Track upstream advisories for updated mitigations.\n\n"
                    f"## Source Reporting\n\n"
                    f"* [{source_name}: Read Full Report]({link})\n"
                )
                candidates.append({
                    "title": title,
                    "slug": slugify(title),
                    "categories": cats,
                    "body": body,
                })
        except Exception as e:
            print(f"WARN: {source_name} RSS skipped ({e})")

    return candidates

def main():
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    existing = get_existing_slugs()
    created = 0

    for art in build_articles():
        if created >= MAX_ARTICLES:
            break
        if not art["slug"] or art["slug"] in existing:
            continue

        safe_title = art["title"].replace('"', '\\"')
        cats = " ".join(art["categories"])
        fname = f"_posts/{today}-{art['slug']}.md"

        content = (
            f"---\n"
            f"layout: post\n"
            f"title: \"{safe_title}\"\n"
            f"date: {today} 00:0{created}:00 +0000\n"
            f"categories: {cats}\n"
            f"---\n\n"
            f"{art['body']}"
        )

        with open(fname, "w", encoding="utf-8") as f:
            f.write(content)
        existing.add(art["slug"])
        created += 1
        print(f"CREATED: {fname} [{cats}]")

    print(f"DONE: Generated {created} new standalone article(s).")

if __name__ == "__main__":
    main()
