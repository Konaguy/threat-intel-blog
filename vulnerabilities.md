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
      <p class="w50-sub">Rolling 60-day Patch Tuesday CVEs ({{ site.data.win_top50.releases | join: ', ' }}) — Auto-synced: {{ site.data.win_top50.last_updated }}</p>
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
const win50 = {{ site.data.win_top50.items | jsonify }};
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
