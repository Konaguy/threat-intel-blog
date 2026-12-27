---
layout: post
title: "CISA KEV Briefing: December 27, 2026"
date: 2026-12-27
categories: [cve, threat-intel]
---

### Executive Summary

The Cybersecurity and Infrastructure Security Agency (CISA) has added ten vulnerabilities to its Known Exploited Vulnerabilities (KEV) catalog based on active exploitation evidence. This briefing covers the latest additions spanning enterprise software, collaboration tools, mobile operating systems, and backup solutions. Organizations must prioritize these patches in compliance with Binding Operational Directive (BOD) 26-04, assessing external exposure and performing required forensic triage where indicated.

### Vulnerability Breakdown

| CVE ID | Vendor / Product | Known Ransomware Use | Required Action | Due Date |
| :--- | :--- | :--- | :--- | :--- |
| **CVE-2026-156442** | Quantum CatDV Server | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2026-12-26 |
| **CVE-2026-156441** | Quantum CatDV Server | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2026-12-26 |
| **CVE-2026-125615** | Six Apart Movable Type | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2026-12-26 |
| **CVE-2026-144980** | Six Apart Movable Type | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2026-12-26 |
| **CVE-2026-138442** | ServiceNow AI Platform | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2026-12-25 |
| **CVE-2026-145459** | Apple iOS and iPadOS | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2026-12-25 |
| **CVE-2026-152070** | Acronis Backup (cPanel & WHM) | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2027-01-01 |
| **CVE-2026-152079** | Acronis Backup (cPanel & WHM) | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2027-01-01 |
| **CVE-2026-146888** | Mitel MiCollab | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2026-12-21 |
| **CVE-2026-146879** | Mitel MiCollab | Unknown | Apply vendor mitigations, comply with BOD 26-04 and CISA Forensics Triage Requirements, evaluate internet exposure. | 2026-12-21 |

### Defender Takeaways

- **Immediate Remediation Focus:** Several of the listed KEV entries (including those for Quantum CatDV, Six Apart Movable Type, ServiceNow AI Platform, Apple iOS/iPadOS, and Mitel MiCollab) feature remediation deadlines that have already passed. Security teams should immediately verify that all affected assets have been patched or mitigated.
- **Forensic Triage Mandate:** Multiple entries—specifically CVE-2026-156442, CVE-2026-156441, CVE-2026-125615, CVE-2026-138442, CVE-2026-145459, CVE-2026-146888, and CVE-2026-152070—flag requirements for CISA's Forensics Triage. Defenders must execute thorough log analysis and artifact collection on these systems to identify potential pre-patch compromise.
- **Attack Surface Management:** Prioritize internet-facing instances of enterprise servers (such as Movable Type, CatDV, and ServiceNow) to minimize remote unauthenticated access vectors like OS command injection, authentication bypass, and unsafe reflection.