---
layout: post
title: "CISA KEV Briefing - December 27, 2026"
date: 2026-12-27
categories: [cisa-kev, vulnerabilities, cloud-ai]
---

### Executive Summary
CISA has added multiple vulnerabilities to its Known Exploited Vulnerabilities (KEV) catalog spanning enterprise software, collaboration tools, mobile operating systems, and backup solutions. Organizations must review assets against these newly listed flaws and apply vendor mitigations in alignment with Binding Operational Directive (BOD) 26-04.

### Vulnerability Breakdown

| CVE ID | Vendor/Product | Known Ransomware Use | Required Action | Due Date |
| :--- | :--- | :--- | :--- | :--- |
| **CVE-2026-156442** | Quantum CatDV Server | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines; ensure forensics triage. | 2026-12-26 |
| **CVE-2026-156441** | Quantum CatDV Server | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines; ensure forensics triage. | 2026-12-26 |
| **CVE-2026-125615** | Six Apart Movable Type | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines; ensure forensics triage. | 2026-12-26 |
| **CVE-2026-144980** | Six Apart Movable Type | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines. | 2026-12-26 |
| **CVE-2026-138442** | ServiceNow AI Platform | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines; ensure forensics triage. | 2026-12-25 |
| **CVE-2026-145459** | Apple iOS and iPadOS | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines; ensure forensics triage. | 2026-12-25 |
| **CVE-2026-152070** | Acronis Backup | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines. | 2027-01-01 |
| **CVE-2026-152079** | Acronis Backup | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines. | 2027-01-01 |
| **CVE-2026-146888** | Mitel MiCollab | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines; ensure forensics triage. | 2026-12-21 |
| **CVE-2026-146879** | Mitel MiCollab | Unknown | Apply mitigations per vendor instructions and BOD 26-04 guidelines. | 2026-12-21 |

### Defender Takeaways
* **Prioritize Immediate Action:** Several entries have past or imminent compliance due dates under BOD 26-04. Verify that patching and mitigations are fully deployed across internet-exposed assets.
* **Remote Code Execution and Authentication Risks:** Multiple flaws (such as Quantum CatDV's missing authentication and Movable Type's OS command injection) permit unauthenticated remote attackers to gain administrative footing or execute arbitrary system commands. Isolate vulnerable instances if patches are delayed.
* **Forensic Preparedness:** Entries flagged with forensic triage requirements demand thorough artifact collection if compromise is suspected, ensuring alignment with CISA’s implementation guidance.