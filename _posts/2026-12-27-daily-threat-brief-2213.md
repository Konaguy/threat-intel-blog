---
layout: post
title: "CISA KEV Flooded with Critical Enterprise and AI Platform Flaws Amid Major Telecom Data Breaches"
date: 2026-12-28
categories: [cisa-kev, vulnerabilities]
---

### Executive Summary
CISA's Known Exploited Vulnerabilities catalog has expanded significantly with twenty new high-severity entries, ranging from enterprise collaboration tool flaws to critical vulnerabilities in the ServiceNow AI Platform. Meanwhile, telecommunications giants Vodafone UK and Rogers Communications disclosed separate customer data breaches exposing sensitive financial and personal details. Security engineering teams must prioritize urgent remediation of newly cataloged enterprise edge appliances and AI infrastructure while hardening internal access controls against ongoing supply chain and data exfiltration vectors.

### CISA KEV Additions

| CVE ID | Vendor / Product | Ransomware Use | Required Action | Due Date |
| :--- | :--- | :--- | :--- | :--- |
| CVE-2026-156442 | Quantum CatDV | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-26 |
| CVE-2026-156441 | Quantum CatDV | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-26 |
| CVE-2026-125615 | Six Apart Movable Type | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-26 |
| CVE-2026-144980 | Six Apart Movable Type | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-26 |
| CVE-2026-138442 | ServiceNow AI Platform | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-25 |
| CVE-2026-145459 | Apple iOS and iPadOS | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-25 |
| CVE-2026-152070 | Acronis Backup | Unknown | Apply vendor mitigations per BOD 26-04 | 2027-01-01 |
| CVE-2026-152079 | Acronis Backup | Unknown | Apply vendor mitigations per BOD 26-04 | 2027-01-01 |
| CVE-2026-146888 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-146879 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-146868 | Mitel MiCollab & MiVoice | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-146859 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-146857 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-155117 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-155111 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-155112 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-151754 | Barracuda Networks ESG | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-20 |
| CVE-2026-154269 | Drupal Core | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-20 |
| CVE-2026-133146 | Ping Identity PingAM | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-20 |
| CVE-2022-32793 | Apple Multiple Products | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-19 |

### Breaking Threat News

* **[Vodafone UK Data Breach Exposes Customer Banking Details](https://www.bleepingcomputer.com/news/security/vodafone-data-breach-exposes-banking-details-of-some-uk-customers/)**: Vodafone confirmed a security incident impacting fewer than 25,000 UK customers, risking the exposure of personal information, bank account specifics, and partial payment card data. Affected customers should monitor financial accounts closely for fraudulent activities.
* **[Rogers Communications Warns of Customer Data Breach](https://www.bleepingcomputer.com/news/security/rogers-warns-of-data-breach-impacting-internet-and-tv-customers/)**: Canadian telecommunications provider Rogers Communications notified internet and TV subscribers of an unauthorized access event targeting an internal system holding consumer information. The breach underscores ongoing targeting of telecommunications infrastructure and third-party data repositories.

### Defender Takeaways

* **Prioritize AI and Edge Appliance Patching**: Immediately review and patch edge infrastructure and enterprise platforms, specifically addressing the newly listed ServiceNow AI Platform (CVE-2026-138442) and Barracuda Email Security Gateway (CVE-2026-151754) vulnerabilities.
* **Audit Identity and Access Management (IAM)**: Investigate self-service registration paths and identity provider configurations to protect against privilege escalation flaws such as those identified in Ping Identity PingAM (CVE-2026-133146).
* **Enhance Telemetry Monitoring for Telecom and SaaS Providers**: Given recent high-profile supply chain and carrier data breaches, review internal access logs, session tokens, and data-loss prevention (DLP) controls around customer-facing databases.