---
layout: post
title: "CISA KEV Briefing: Quantum & Six Apart Vulnerabilities"
date: 2026-12-27
categories: [cve, threat-intel]
---

### Executive Summary

The Cybersecurity and Infrastructure Security Agency (CISA) added three newly exploited vulnerabilities to its Known Exploited Vulnerabilities (KEV) catalog. These entries affect Quantum CatDV Server and Six Apart Movable Type. All three vulnerabilities carry a mandated remediation due date of December 26, 2026, and require organizations to follow CISA’s BOD 26-04 guidance alongside applicable forensics triage requirements. 

### Vulnerability Breakdown

* **CVE ID:** CVE-2026-156442
  * **Vendor/Product:** Quantum CatDV Server
  * **Known Ransomware Use:** Unknown
  * **Required Action:** Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA's BOD 26-04 guidelines and forensics triage requirements. Evaluate internet exposure and discontinue use if mitigations are unavailable.
  * **Due Date:** 2026-12-26

* **CVE ID:** CVE-2026-156441
  * **Vendor/Product:** Quantum CatDV Server
  * **Known Ransomware Use:** Unknown
  * **Required Action:** Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA's BOD 26-04 guidelines and forensics triage requirements. Evaluate internet exposure and discontinue use if mitigations are unavailable.
  * **Due Date:** 2026-12-26

* **CVE ID:** CVE-2026-125615
  * **Vendor/Product:** Six Apart Movable Type
  * **Known Ransomware Use:** Unknown
  * **Required Action:** Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA's BOD 26-04 guidelines and forensics triage requirements. Evaluate internet exposure and discontinue use if mitigations are unavailable.
  * **Due Date:** 2026-12-26

### Defender Takeaways

* **Unauthenticated Access Risks:** CVE-2026-156441 allows remote unauthenticated attackers to create arbitrary user accounts, including administrator profiles, on Quantum CatDV Server. Defenders should immediately audit user and administrative accounts for unauthorized additions.
* **Remote Code Execution and SQLi:** The combination of OS command injection in Six Apart Movable Type (`mt-wizard.cgi` via CVE-2026-125615) and SQL injection in Quantum CatDV (CVE-2026-156442) presents critical exposure points for internet-facing assets. 
* **Compliance and Triage:** Because these flaws are actively exploited, affected organizations must adhere strictly to CISA's BOD 26-04 directives, conduct necessary forensic triage to check for prior compromise, and apply vendor-supplied patches or mitigations immediately.