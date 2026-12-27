---
layout: post
title: "CISA KEV Briefing: December 27, 2026"
date: 2026-12-27
categories: [cisa-kev, vulnerabilities, cloud-ai]
---

### Executive Summary

The Cybersecurity and Infrastructure Security Agency (CISA) has added ten vulnerabilities to its Known Exploited Vulnerabilities (KEV) catalog, spanning enterprise collaboration tools, backup plugins, mobile platforms, and cloud-adjacent AI systems. Notable additions include critical remote code execution flaws in the ServiceNow AI Platform, Six Apart Movable Type, and Quantum CatDV Server, many of which allow unauthenticated attackers to compromise underlying infrastructure or application logic. Organizations must prioritize these patches in accordance with CISA’s BOD 26-04 guidelines, paying strict attention to exposed perimeter services and executing mandatory forensic triage where specified.

### Vulnerability Breakdown

| CVE ID | Vendor / Product | Known Ransomware Use | Required Action | Due Date |
| :--- | :--- | :--- | :--- | :--- |
| [CVE-2026-156442](https://nvd.nist.gov/vuln/detail/CVE-2026-156442) | Quantum / CatDV | Unknown | Apply vendor mitigations, comply with BOD 26-04, and execute forensics triage. | 2026-12-26 |
| [CVE-2026-156441](https://nvd.nist.gov/vuln/detail/CVE-2026-156441) | Quantum / CatDV | Unknown | Apply vendor mitigations, comply with BOD 26-04, and execute forensics triage. | 2026-12-26 |
| [CVE-2026-125615](https://nvd.nist.gov/vuln/detail/CVE-2026-125615) | Six Apart / Movable Type | Unknown | Apply vendor mitigations, comply with BOD 26-04, and execute forensics triage. | 2026-12-26 |
| [CVE-2026-144980](https://nvd.nist.gov/vuln/detail/CVE-2026-144980) | Six Apart / Movable Type | Unknown | Apply vendor mitigations and comply with BOD 26-04 guidance. | 2026-12-26 |
| [CVE-2026-138442](https://nvd.nist.gov/vuln/detail/CVE-2026-138442) | ServiceNow / AI Platform | Unknown | Apply vendor mitigations, comply with BOD 26-04, and execute forensics triage. | 2026-12-25 |
| [CVE-2026-145459](https://nvd.nist.gov/vuln/detail/CVE-2026-145459) | Apple / iOS and iPadOS | Unknown | Apply vendor mitigations, comply with BOD 26-04, and execute forensics triage. | 2026-12-25 |
| [CVE-2026-152070](https://nvd.nist.gov/vuln/detail/CVE-2026-152070) | Acronis / Backup | Unknown | Apply vendor mitigations and comply with BOD 26-04 guidance. | 2027-01-01 |
| [CVE-2026-152079](https://nvd.nist.gov/vuln/detail/CVE-2026-152079) | Acronis / Backup | Unknown | Apply vendor mitigations and comply with BOD 26-04 guidance. | 2027-01-01 |
| [CVE-2026-146888](https://nvd.nist.gov/vuln/detail/CVE-2026-146888) | Mitel / MiCollab | Unknown | Apply vendor mitigations, comply with BOD 26-04, and execute forensics triage. | 2026-12-21 |
| [CVE-2026-146879](https://nvd.nist.gov/vuln/detail/CVE-2026-146879) | Mitel / MiCollab | Unknown | Apply vendor mitigations and comply with BOD 26-04 guidance. | 2026-12-21 |

### Defender Takeaways

* **Prioritize Cloud and AI Infrastructure Exposures:** The inclusion of CVE-2026-138442 (ServiceNow AI Platform unsafe reflection) emphasizes that enterprise AI and cloud management platforms are active targets. Verify that sandbox restrictions are intact and review access controls for external-facing platform connectors.
* **Audit Internet-Facing CMS and Collaboration Gateways:** Vulnerabilities such as Six Apart's Movable Type OS command injection (CVE-2026-125615) and Mitel MiCollab’s remote command execution flaws (CVE-2026-146888) allow unauthenticated attackers full system access. Security engineering teams should immediately validate network perimeters to ensure these administrative interfaces are not exposed directly to the public internet.
* **Enforce CISA BOD 26-04 Compliance and Forensic Readiness:** Several newly added entries require mandatory forensic triage upon discovery. SOC and incident response teams should prepare playbooks to capture artifact states—specifically looking for newly created rogue administrator accounts (as seen in Quantum CatDV's CVE-2026-156441) or unexpected script executions prior to applying patches.