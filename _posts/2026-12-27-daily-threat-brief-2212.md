---
layout: post
title: "CISA Adds 20 Exploited Flaws to KEV Catalog Amid Telecom Breach Wave"
date: 2026-12-28
categories: [cisa-kev, vulnerabilities, cloud-ai]
---

### Executive Summary
CISA has aggressively expanded its Known Exploited Vulnerabilities (KEV) catalog with 20 critical flaws, spanning enterprise applications, network gateways, and notably the ServiceNow AI Platform. Concurrently, major telecommunications providers Vodafone and Rogers Communications have disclosed significant data breaches exposing customer financial and personal records. Security teams must prioritize rapid triage of the newly added KEV items while reinforcing perimeter defenses against ongoing credential and data exfiltration campaigns.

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
| CVE-2026-146868 | Mitel MiCollab / MiVoice | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-146859 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-146857 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-155117 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-155111 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-155112 | Mitel MiCollab | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |
| CVE-2026-151754 | Barracuda Networks ESG | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-20 |
| CVE-2026-154269 | Drupal Core | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-20 |
| CVE-2026-133146 | Ping Identity PingAM | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-20 |
| CVE-2022-32793 | Apple Multiple Products | Unknown | Apply vendor mitigations per BOD 26-04 | 2026-12-21 |

### Breaking Threat News

* **[Vodafone Data Breach Exposes UK Customer Banking Details](https://www.bleepingcomputer.com/news/security/vodafone-data-breach-exposes-banking-details-of-some-uk-customers/)**  
  Vodafone confirmed an incident impacting fewer than 25,000 UK customers, risking the exposure of personal profiles, bank accounts, and partial payment details. The compromise highlights ongoing risks to telecommunications infrastructure and third-party data repositories.
* **[Rogers Communications Warns of Customer Data Breach](https://www.bleepingcomputer.com/news/security/rogers-warns-of-data-breach-impacting-internet-and-tv-customers/)**  
  Canadian telecom titan Rogers Communications issued alerts regarding unauthorized access to internal systems containing internet and television customer information. Security teams are monitoring for downstream credential stuffing and targeted phishing campaigns.

### Defender Takeaways

* **Prioritize AI and Edge Infrastructure Patches:** Address the ServiceNow AI Platform unsafe reflection flaw (CVE-2026-138442) and edge gateways such as Barracuda ESG immediately to prevent unauthenticated remote code execution.
* **Audit Identity and Access Management (IAM) Realms:** Review self-service registration configurations in enterprise identity providers like PingAM (CVE-2026-133146) to ensure reserved usernames and roles cannot be hijacked.
* **Enhance Telecommunications Monitoring:** In light of recent major carrier breaches, SOC teams should enforce strict anomalous behavior detection for internal administrative tooling and customer support database queries.