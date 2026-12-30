#!/usr/bin/env python3
import json
import os
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "THREATBRIEF-AI-Intel-Sync/1.0"
}

AI_PACKAGES = [
    "langchain", "langchain-core", "langchain-community",
    "torch", "transformers", "gradio", "ray", "vllm",
    "ollama", "chromadb", "qdrant-client", "mcp", "litellm"
]

ARXIV_URL = (
    "https://export.arxiv.org/api/query?"
    "search_query=cat:cs.CR+AND+(all:%22prompt+injection%22+OR+all:%22agentic%22+OR+all:%22LLM+security%22+OR+all:%22jailbreak%22)"
    "&sortBy=submittedDate&sortOrder=descending&max_results=8"
)

def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))

def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": HEADERS["User-Agent"]})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8", errors="replace")

def fetch_ai_cves():
    seen = {}
    for pkg in AI_PACKAGES:
        url = f"https://api.github.com/advisories?ecosystem=pip&affects={urllib.parse.quote(pkg)}&per_page=8"
        try:
            items = fetch_json(url)
            for adv in items:
                cve = adv.get("cve_id") or adv.get("ghsa_id")
                if not cve or cve in seen:
                    continue
                sev = (adv.get("severity") or "medium").capitalize()
                pub = (adv.get("published_at") or "")[:10]
                summary = (adv.get("summary") or "AI/ML framework vulnerability").strip()
                cvss = (adv.get("cvss") or {}).get("score")
                seen[cve] = {
                    "id": cve,
                    "package": pkg,
                    "severity": sev,
                    "cvss": cvss if isinstance(cvss, (int, float)) else 0.0,
                    "published": pub,
                    "summary": summary,
                    "url": adv.get("html_url") or f"https://nvd.nist.gov/vuln/detail/{cve}"
                }
        except Exception as e:
            print(f"WARN: GHSA query skipped for {pkg} ({e})")

    sev_rank = {"Critical": 4, "High": 3, "Medium": 2, "Moderate": 2, "Low": 1}
    ranked = sorted(
        seen.values(),
        key=lambda x: (x["published"], sev_rank.get(x["severity"], 0), x["cvss"]),
        reverse=True
    )
    return ranked[:35]

def fetch_arxiv_research():
    papers = []
    try:
        xml_text = fetch_text(ARXIV_URL)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        root = ET.fromstring(xml_text)
        for entry in root.findall("a:entry", ns):
            title = " ".join((entry.findtext("a:title", "", ns) or "").split())
            summary = " ".join((entry.findtext("a:summary", "", ns) or "").split())
            link = (entry.findtext("a:id", "", ns) or "").strip()
            pub = (entry.findtext("a:published", "", ns) or "")[:10]
            if title and link:
                papers.append({
                    "title": title,
                    "published": pub,
                    "summary": summary[:240] + ("..." if len(summary) > 240 else ""),
                    "url": link
                })
    except Exception as e:
        print(f"WARN: arXiv fetch skipped ({e})")
    return papers

def main():
    now = datetime.now(timezone.utc)
    cves = fetch_ai_cves()
    research = fetch_arxiv_research()

    payload = {
        "last_updated": now.strftime("%B %d, %Y %H:%M UTC"),
        "cve_count": len(cves),
        "research_count": len(research),
        "cves": cves,
        "research": research
    }

    os.makedirs("_data", exist_ok=True)
    with open("_data/ai_intel.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"SUCCESS: Synced {len(cves)} AI/ML CVEs and {len(research)} arXiv papers to _data/ai_intel.json")

if __name__ == "__main__":
    main()
