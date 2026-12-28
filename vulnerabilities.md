---
layout: section
title: "Vulnerabilities"
permalink: /vulnerabilities/
category_slug: vulnerabilities
description: "Zero-days, critical patches, and enterprise vulnerability advisories."
---


<style>
.w50-wrap{background:#090b10;color:#e2e8f0;border:1px solid #1e293b;border-top:3px solid #e11d48;border-radius:8px;padding:1.4rem;margin:1.5rem 0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.45)}
.w50-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.85rem;border-bottom:1px solid #1e293b;padding-bottom:1rem;margin-bottom:1rem}
.w50-title{margin:0;font-family:'JetBrains Mono',monospace;font-size:1.3rem;letter-spacing:.06em;color:#f8fafc}.w50-title span{color:#e11d48}
.w50-sub{margin:.2rem 0 0;font-size:.82rem;color:#94a3b8}
.w50-bar{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;justify-content:space-between;margin-bottom:1rem}
.w50-btns{display:flex;flex-wrap:wrap;gap:.4rem}
.w50-btn{background:#111827;color:#cbd5e1;border:1px solid #334155;padding:.4rem .8rem;border-radius:4px;font-family:'JetBrains Mono',monospace;font-size:.75rem;cursor:pointer}
.w50-btn:hover{border-color:#e11d48;color:#fff}.w50-btn.active{background:#e11d48;border-color:#e11d48;color:#fff}
.w50-search{background:#0f141e;color:#f8fafc;border:1px solid #334155;border-radius:4px;padding:.45rem .75rem;font-family:monospace;font-size:.8rem;min-width:230px}
.w50-table-wrap{overflow-x:auto;border:1px solid #1e293b;border-radius:6px;background:#0f141e}
.w50-table{width:100%;border-collapse:collapse;font-size:.8rem;font-family:'JetBrains Mono',monospace}
.w50-table th{text-align:left;padding:.6rem .65rem;border-bottom:1px solid #334155;color:#94a3b8;font-size:.72rem;text-transform:uppercase;background:#0b0f17}
.w50-table td{padding:.55rem .65rem;border-bottom:1px solid #1e293b;vertical-align:top;line-height:1.45}
.w50-table tbody tr:hover{background:rgba(225,29,72,.08)}
.w50-badge{display:inline-block;padding:.15rem .45rem;border-radius:3px;font-size:.7rem;font-weight:700;text-transform:uppercase}
.sev-crit{background:rgba(225,29,72,.2);color:#fda4af;border:1px solid #e11d48}
.sev-high{background:rgba(245,158,11,.18);color:#fcd34d;border:1px solid #f59e0b}
.sev-med{background:rgba(56,189,248,.16);color:#7dd3fc;border:1px solid #38bdf8}
.w50-link{color:#38bdf8;text-decoration:none;border-bottom:1px dotted #38bdf8}.w50-link:hover{color:#fff}
.w50-msrc{color:#fca5a5;text-decoration:none;border-bottom:1px dotted #fca5a5;font-size:.74rem}.w50-msrc:hover{color:#fff}
</style>

<div class="w50-wrap">
  <div class="w50-head">
    <div>
      <h2 class="w50-title">TOP 50 <span>WINDOWS 11 &amp; WINDOWS SERVER</span> VULNERABILITIES</h2>
      <p class="w50-sub">High-impact &amp; actively exploited CVEs with NIST NVD details, Microsoft MSRC advisories, and remediations</p>
    </div>
    <span id="w50-count" style="font-family:monospace;font-size:.8rem;color:#38bdf8">SHOWING 50 OF 50</span>
  </div>
  <div class="w50-bar">
    <div class="w50-btns">
      <button class="w50-btn active" data-f="all">ALL (50)</button>
      <button class="w50-btn" data-f="win11">WINDOWS 11</button>
      <button class="w50-btn" data-f="server">WINDOWS SERVER</button>
      <button class="w50-btn" data-f="critical">CRITICAL ONLY</button>
    </div>
    <input id="w50-search" class="w50-search" type="text" placeholder="Filter CVE, component, or fix...">
  </div>
  <div class="w50-table-wrap">
    <table class="w50-table">
      <thead><tr><th>#</th><th>CVE ID (NVD)</th><th>Target OS</th><th>Component / Vector</th><th>Severity</th><th>Remediation &amp; MSRC Guide</th></tr></thead>
      <tbody id="win50-tbody"></tbody>
    </table>
  </div>
</div>

<script>
const win50=[
["CVE-2025-29824","Win 11 / Server","CLFS Driver EoP (Zero-Day / Ransomware)","Critical","Apply Apr 2025 Patch Tuesday update; monitor CLFS kernel anomalies."],
["CVE-2025-24983","Win 11 / Server","Win32k Kernel EoP (Zero-Day)","High","Apply Mar 2025 cumulative update; restrict local interactive logons."],
["CVE-2025-24993","Win 11 / Server","Windows NTFS RCE via VHD (Zero-Day)","High","Apply Mar 2025 update; block untrusted VHD/VHDX auto-mounting."],
["CVE-2025-24985","Win 11 / Server","Fast FAT File System Driver RCE","High","Apply Mar 2025 update; block untrusted USB/VHD media via Intune/GPO."],
["CVE-2025-21418","Win 11 / Server","Ancillary Function Driver (AFD) EoP","High","Apply Feb 2025 cumulative update; enforce least-privilege accounts."],
["CVE-2025-21333","Win 11 / Server","Hyper-V NT Kernel Integration VSP EoP","High","Apply Jan 2025 update; isolate Hyper-V management interfaces."],
["CVE-2025-21334","Win 11 / Server","Hyper-V NT Kernel Integration VSP EoP","High","Apply Jan 2025 update; harden Hyper-V host & guest integration."],
["CVE-2025-21335","Win 11 / Server","Hyper-V NT Kernel Integration VSP EoP","High","Apply Jan 2025 update; patch all Hyper-V hosts and VMs."],
["CVE-2025-21298","Win 11 / Server","Windows OLE Zero-Click RCE (RTF)","Critical","Apply Jan 2025 update; read Outlook emails in plain text & block RTF."],
["CVE-2025-24054","Win 11 / Server","NTLM Hash Disclosure Spoofing (.library-ms)","High","Apply Mar 2025 update; block outbound SMB (TCP 445) & disable NTLMv1."],
["CVE-2024-49112","Windows Server","LDAP Zero-Click RCE (LDAPNightmare)","Critical","Apply Dec 2024 update immediately on all Domain Controllers; block external CLDAP."],
["CVE-2024-43451","Win 11 / Server","NTLM Hash Disclosure Spoofing","High","Apply Nov 2024 update; block outbound SMB 445 and enforce SMB signing."],
["CVE-2024-43573","Win 11 / Server","Windows MSHTML Platform Spoofing","High","Apply Oct 2024 update; disable legacy IE/MSHTML rendering where possible."],
["CVE-2024-43572","Win 11 / Server","Microsoft Management Console (MMC) RCE","High","Apply Oct 2024 update; block untrusted .msc files at email/web gateways."],
["CVE-2024-38063","Win 11 / Server","Windows TCP/IP (IPv6) Zero-Click RCE","Critical","Apply Aug 2024 update; disable IPv6 if unpatched and unused."],
["CVE-2024-38077","Windows Server","RD Licensing Service RCE (MadLicense)","Critical","Apply Jul 2024 update; disable RDL service if not required on server."],
["CVE-2024-38112","Win 11 / Server","Windows MSHTML Platform Spoofing","High","Apply Jul 2024 update; block .url/.mht attachments at email gateway."],
["CVE-2024-38178","Win 11 / Server","Scripting Engine Memory Corruption RCE","High","Apply Aug 2024 update; restrict legacy Edge IE-mode/JScript execution."],
["CVE-2024-38014","Win 11 / Server","Windows Installer EoP","High","Apply Sep 2024 update; disable AlwaysInstallElevated in GPO."],
["CVE-2024-38217","Win 11 / Server","Mark of the Web (MotW) Security Bypass","Medium","Apply Sep 2024 update; enforce ASR rules and Defender SmartScreen."],
["CVE-2024-38106","Win 11 / Server","Windows Kernel Race Condition EoP","High","Apply Aug 2024 update; enable HVCI / Memory Integrity."],
["CVE-2024-38107","Win 11 / Server","Power Dependency Coordinator EoP","High","Apply Aug 2024 update; audit local admin & service permissions."],
["CVE-2024-38193","Win 11 / Server","Windows AFD for WinSock EoP","High","Apply Aug 2024 update; enable EDR kernel-exploit behavioral rules."],
["CVE-2024-35250","Win 11 / Server","Windows Kernel-Mode Driver (ks.sys) EoP","High","Apply Jun 2024 update; enable HVCI and Vulnerable Driver Blocklist."],
["CVE-2024-30051","Win 11 / Server","Desktop Window Manager (DWM) Core EoP","High","Apply May 2024 update; patch endpoints used by QakBot/ransomware loaders."],
["CVE-2024-30040","Win 11 / Server","Windows MSHTML Security Feature Bypass","High","Apply May 2024 update; enforce Office/OLE ASR block rules."],
["CVE-2024-26169","Win 11 / Server","Windows Error Reporting Service EoP","High","Apply Mar 2024 update; monitor unauthorized SYSTEM spawns from werfault."],
["CVE-2024-21412","Win 11 / Server","Internet Shortcut Files MotW Bypass","High","Apply Feb 2024 update; block .url/.lnk shortcuts from external sources."],
["CVE-2024-21351","Win 11 / Server","Windows SmartScreen Security Bypass","High","Apply Feb 2024 update; enforce WDAC / AppLocker allowlisting."],
["CVE-2024-20674","Win 11 / Server","Windows Kerberos Security Feature Bypass","Critical","Apply Jan 2024 update; enforce Kerberos armoring (FAST) & SMB signing."],
["CVE-2024-21338","Win 11 / Server","Windows Kernel (AppLocker appid.sys) EoP","High","Apply Feb 2024 update; restrict admin-to-kernel BYOVD paths."],
["CVE-2023-36025","Win 11 / Server","Windows SmartScreen Security Bypass","High","Apply Nov 2023 update; block .url files via email & browser policies."],
["CVE-2023-36033","Win 11 / Server","Windows DWM Core Library EoP","High","Apply Nov 2023 update; maintain current cumulative OS baselines."],
["CVE-2023-36036","Win 11 / Server","Cloud Files Mini Filter Driver EoP","High","Apply Nov 2023 update; enable kernel-mode exploit protection."],
["CVE-2023-36884","Win 11 / Server","Office & Windows HTML RCE","Critical","Apply Aug 2023 update; enable Defender ASR rule blocking Office child processes."],
["CVE-2023-36874","Win 11 / Server","Windows Error Reporting Service EoP","High","Apply Jul 2023 update; restrict non-admin write access to WER folders."],
["CVE-2023-32019","Win 11 / Server","Windows Kernel Memory Info Disclosure","Medium","Apply Jun 2023 update and enable the required Microsoft registry mitigation key."],
["CVE-2023-29336","Win 11 / Server","Win32k Privilege Escalation","High","Apply May 2023 update; enable Win32k syscall filtering where supported."],
["CVE-2023-28252","Win 11 / Server","Windows CLFS Driver EoP (Nokoyawa)","High","Apply Apr 2023 update; monitor suspicious .blf log file creation."],
["CVE-2023-24880","Win 11 / Server","Windows SmartScreen Security Bypass","Medium","Apply Mar 2023 update; enforce SmartScreen in Block mode via Intune."],
["CVE-2023-23397","Win 11 / Server","Outlook / NTLM Hash Relay EoP","Critical","Apply Mar 2023 Office/Windows updates; block outbound TCP 445 & add users to Protected Users."],
["CVE-2023-21768","Win 11 / Server","Windows AFD for WinSock EoP","High","Apply Jan 2023 cumulative update across all Win 11 & Server 2022 hosts."],
["CVE-2023-21674","Win 11 / Server","Windows ALPC Sandbox Escape EoP","High","Apply Jan 2023 update; keep browser sandboxes and OS kernels current."],
["CVE-2022-37969","Win 11 / Server","Windows CLFS Driver EoP","High","Apply Sep 2022 update; audit local privilege escalation telemetry."],
["CVE-2022-30190","Win 11 / Server","Windows MSDT RCE (Follina)","High","Apply Jun 2022 update; disable ms-msdt URL protocol handler in Registry."],
["CVE-2022-26923","Windows Server","AD CS Certificate Escalation (Certifried)","High","Apply May 2022 DC update; enforce StrongCertificateBindingEnforcement."],
["CVE-2022-21907","Win 11 / Server","HTTP Protocol Stack (http.sys) RCE","Critical","Apply Jan 2022 update; disable EnableTrailerSupport registry key if unpatched."],
["CVE-2021-42287","Windows Server","AD Domain Services EoP (noPac / SamAccountName)","High","Apply Nov 2021 DC update; set ms-DS-MachineAccountQuota to 0."],
["CVE-2021-34527","Win 11 / Server","Windows Print Spooler RCE (PrintNightmare)","Critical","Apply Jul 2021+ patches; disable Print Spooler on Domain Controllers & restrict Point and Print."],
["CVE-2020-1472","Windows Server","Netlogon Elevation of Privilege (Zerologon)","Critical","Apply Aug 2020/Feb 2021 DC updates; enforce FullSecureChannelProtection."]
];
let w50Filter="all";
function renderWin50(){
  const q=(document.getElementById("w50-search").value||"").toLowerCase();
  const rows=win50.filter(r=>{
    const os=r[1].toLowerCase(), sev=r[3].toLowerCase();
    if(w50Filter==="win11" && !os.includes("11")) return false;
    if(w50Filter==="server" && !os.includes("server")) return false;
    if(w50Filter==="critical" && sev!=="critical") return false;
    if(q && !r.join(" ").toLowerCase().includes(q)) return false;
    return true;
  });
  document.getElementById("w50-count").textContent=`SHOWING ${rows.length} OF ${win50.length}`;
  const tb=document.getElementById("win50-tbody"); tb.innerHTML="";
  rows.forEach((r,i)=>{
    const cls=r[3]==="Critical"?"sev-crit":r[3]==="High"?"sev-high":"sev-med";
    const tr=document.createElement("tr");
    tr.innerHTML=`<td style="color:#64748b">${i+1}</td>
      <td><a class="w50-link" href="https://nvd.nist.gov/vuln/detail/${r[0]}" target="_blank" rel="noopener noreferrer">${r[0]} ↗</a></td>
      <td style="color:#cbd5e1">${r[1]}</td>
      <td style="color:#f8fafc">${r[2]}</td>
      <td><span class="w50-badge ${cls}">${r[3]}</span></td>
      <td style="color:#cbd5e1">${r[4]} <br><a class="w50-msrc" href="https://msrc.microsoft.com/update-guide/vulnerability/${r[0]}" target="_blank" rel="noopener noreferrer">Microsoft MSRC Advisory ↗</a></td>`;
    tb.appendChild(tr);
  });
}
document.querySelectorAll(".w50-btn").forEach(b=>b.onclick=()=>{
  document.querySelectorAll(".w50-btn").forEach(x=>x.classList.remove("active"));
  b.classList.add("active"); w50Filter=b.dataset.f; renderWin50();
});
document.getElementById("w50-search").addEventListener("input",renderWin50);
renderWin50();
</script>
