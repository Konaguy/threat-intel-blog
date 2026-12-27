---
layout: post
title: "CISA KEV Briefing - December 27, 2026"
date: 2026-12-27
categories: [cve, threat-intel]
---

### Executive Summary

The Cybersecurity and Infrastructure Security Agency (CISA) has added ten vulnerabilities to its Known Exploited Vulnerabilities (KEV) catalog spanning enterprise software, collaboration platforms, mobile operating systems, and backup solutions. These entries highlight active exploitation risks targeting remote code execution, SQL injection, authentication bypass, and local privilege escalation vectors. Organizations must evaluate asset exposure and apply vendor mitigations in compliance with Binding Operational Directive (BOD) 26-04.

### Vulnerability Breakdown

| CVE ID | Vendor / Product | Known Ransomware Use | Required Action | Due Date |
| :--- | :--- | :--- | :--- | :--- |
| **CVE-2026-156442** | Quantum CatDV Server | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2026-12-26 |
| **CVE-2026-156441** | Quantum CatDV Server | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2026-12-26 |
| **CVE-2026-125615** | Six Apart Movable Type | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2026-12-26 |
| **CVE-2026-144980** | Six Apart Movable Type | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2026-12-26 |
| **CVE-2026-138442** | ServiceNow AI Platform | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2026-12-25 |
| **CVE-2026-145459** | Apple iOS and iPadOS | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2026-12-25 |
| **CVE-2026-152070** | Acronis Backup (cPanel & WHM) | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2027-01-01 |
| **CVE-2026-152079** | Acronis Backup (cPanel & WHM) | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2027-01-01 |
| **CVE-2026-146888** | Mitel MiCollab | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2026-12-21 |
| **CVE-2026-146879** | Mitel MiCollab | Unknown | Apply mitigations per vendor instructions; adhere to BOD 26-04 guidelines and Forensics Triage Requirements. Evaluate internet exposure. | 2026-12-21 |

### Defender Takeaways

- **Prioritize Edge and Authentication Controls:** Critical unauthenticated remote code execution and account creation vectors—such as those found in Quantum CatDV (`CVE-2026-156441`), Six Apart Movable Type (`CVE-2026-125615`), and ServiceNow AI Platform (`CVE-2026-138442`)—allow threat actors to rapidly establish initial access. Ensure internet-facing instances are audited, patched, or isolated immediately.
- **Execute Forensics Triage:** Several entries mandate CISA's Forensics Triage Requirements upon discovery or suspicion of compromise. Incident response teams should review host artifacts for unauthorized user creations, command-line anomalies, or abnormal SQL interactions.
- **Review Local and Backup Vectors:** Privileged execution flaws in backup plugins and management systems (e.g., Acronis Backup for cPanel & WHM) demonstrate that internal or local vectors continue to be leveraged for privilege escalation. Restrict permissions and monitor execution logs closely.