---
layout: default
title: The Breach Report
permalink: /breach-report/
---

<style>
.br-wrap{background:#090b10;color:#e2e8f0;border:1px solid #1e293b;border-top:3px solid #e11d48;border-radius:8px;padding:1.5rem;margin:1rem 0 2rem;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.5)}
.br-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:1rem;border-bottom:1px solid #1e293b;padding-bottom:1rem;margin-bottom:1.25rem}
.br-title{margin:0;font-family:'JetBrains Mono',monospace;font-size:1.55rem;letter-spacing:.08em;color:#f8fafc}.br-title span{color:#e11d48}
.br-sub{margin:.3rem 0 0;font-size:.85rem;color:#94a3b8}
.br-kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:.85rem;margin-bottom:1.4rem}
.br-kpi{background:#0f141e;border:1px solid #1e293b;border-left:3px solid #e11d48;border-radius:6px;padding:.9rem 1rem}
.br-kpi.cyan{border-left-color:#38bdf8}.br-kpi.amber{border-left-color:#f59e0b}.br-kpi.rose{border-left-color:#fb7185}
.br-kpi-val{font-family:'JetBrains Mono',monospace;font-size:1.45rem;font-weight:700;color:#f8fafc}
.br-kpi-lbl{font-family:'JetBrains Mono',monospace;font-size:.7rem;color:#94a3b8;text-transform:uppercase;letter-spacing:.06em;margin-top:.2rem}
.br-graphics{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1rem;margin-bottom:1.5rem}
.br-panel{background:#0f141e;border:1px solid #1e293b;border-radius:6px;padding:1.1rem}
.br-panel h3{margin:0 0 .85rem;font-family:'JetBrains Mono',monospace;font-size:.82rem;letter-spacing:.06em;color:#38bdf8;text-transform:uppercase}
.br-bar-row{display:grid;grid-template-columns:135px 1fr 32px;align-items:center;gap:.6rem;margin-bottom:.5rem;font-family:'JetBrains Mono',monospace;font-size:.74rem;cursor:pointer}
.br-bar-row:hover .br-bar-lbl{color:#fff}
.br-bar-lbl{color:#cbd5e1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.br-bar-track{background:#111827;height:10px;border-radius:999px;overflow:hidden;border:1px solid #1e293b}
.br-bar-fill{height:100%;border-radius:999px;background:linear-gradient(90deg,#e11d48,#fb7185)}
.br-bar-num{color:#94a3b8;text-align:right}
.br-vec-bar{display:flex;height:16px;border-radius:6px;overflow:hidden;border:1px solid #334155;margin:.5rem 0 1rem}
.br-vec-legend{display:grid;grid-template-columns:1fr 1fr;gap:.55rem;font-family:'JetBrains Mono',monospace;font-size:.74rem;color:#cbd5e1}
.br-dot{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:.4rem;vertical-align:middle}
.br-filter-bar{display:flex;flex-wrap:wrap;gap:.45rem;align-items:center;justify-content:space-between;background:#0f141e;border:1px solid #1e293b;border-radius:6px;padding:.8rem;margin-bottom:1.25rem}
.br-btns{display:flex;flex-wrap:wrap;gap:.4rem}
.br-btn{background:#111827;color:#cbd5e1;border:1px solid #334155;padding:.4rem .75rem;border-radius:4px;font-family:'JetBrains Mono',monospace;font-size:.73rem;cursor:pointer;text-decoration:none}
.br-btn:hover{border-color:#e11d48;color:#fff}.br-btn.active{background:#e11d48;border-color:#e11d48;color:#fff}
.br-search{background:#090b10;color:#f8fafc;border:1px solid #334155;border-radius:4px;padding:.42rem .75rem;font-family:monospace;font-size:.78rem;min-width:220px}
.br-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:1rem}
.br-card{background:#0f141e;border:1px solid #1e293b;border-top:2px solid #334155;border-radius:6px;padding:1.15rem;display:flex;flex-direction:column;justify-content:space-between;transition:border-color .15s}
.br-card:hover{border-top-color:#e11d48}
.br-card-top{display:flex;justify-content:space-between;align-items:flex-start;gap:.5rem;margin-bottom:.5rem}
.br-org{margin:0;font-size:1.05rem;font-weight:700;color:#f8fafc}
.br-date{font-family:'JetBrains Mono',monospace;font-size:.72rem;color:#94a3b8;white-space:nowrap}
.br-tags{display:flex;flex-wrap:wrap;gap:.35rem;margin-bottom:.75rem}
.br-tag{font-family:'JetBrains Mono',monospace;font-size:.68rem;padding:.15rem .45rem;border-radius:3px;text-transform:uppercase;font-weight:600}
.t-ind{background:rgba(56,189,248,.14);color:#7dd3fc;border:1px solid rgba(56,189,248,.35)}
.t-vec{background:rgba(245,158,11,.14);color:#fcd34d;border:1px solid rgba(245,158,11,.35)}
.br-summary{font-size:.84rem;color:#cbd5e1;line-height:1.5;margin:0 0 .85rem}
.br-impact{background:#090b10;border-left:2px solid #e11d48;padding:.5rem .7rem;font-size:.78rem;color:#fca5a5;margin-bottom:.9rem;font-family:'JetBrains Mono',monospace}
.br-links{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.6rem;padding-top:.7rem;border-top:1px solid #1e293b;font-family:'JetBrains Mono',monospace;font-size:.74rem}
.br-link-actor{color:#fb7185;text-decoration:none;border-bottom:1px dotted #fb7185}.br-link-actor:hover{color:#fff}
.br-link-info{color:#38bdf8;text-decoration:none;border-bottom:1px dotted #38bdf8}.br-link-info:hover{color:#fff}
</style>

<div class="br-wrap">
  <div class="br-head">
    <div>
      <h1 class="br-title">THE <span>2026 BREACH REPORT</span> // LIVE TRACKER</h1>
      <p class="br-sub">Confirmed 2026 cyber attacks indexed by industry, threat actor attribution, and impact — Last Updated: {{ site.time | date: '%B %d, %Y' }}</p>
    </div>
    <div id="br-status" style="font-family:'JetBrains Mono',monospace;font-size:.78rem;color:#38bdf8">SHOWING 18 CONFIRMED BREACHES</div>
  </div>

  <!-- Executive Telemetry KPI Cards -->
  <div class="br-kpis">
    <div class="br-kpi"><div class="br-kpi-val" id="kpi-total">18</div><div class="br-kpi-lbl">Confirmed Breaches</div></div>
    <div class="br-kpi cyan"><div class="br-kpi-val">10</div><div class="br-kpi-lbl">Industries Tracked</div></div>
    <div class="br-kpi rose"><div class="br-kpi-val" id="kpi-actors">10+</div><div class="br-kpi-lbl">Attributed Threat Actors</div></div>
    <div class="br-kpi amber"><div class="br-kpi-val">470M+</div><div class="br-kpi-lbl">Est. Records Impacted</div></div>
  </div>

  <!-- Visual Telemetry Graphics -->
  <div class="br-graphics">
    <div class="br-panel">
      <h3>// Confirmed Breaches by Industry (Click to Filter)</h3>
      <div id="br-ind-chart"></div>
    </div>
    <div class="br-panel">
      <h3>// Primary Initial Access &amp; Attack Vector Mix</h3>
      <div class="br-vec-bar" title="Attack Vector Distribution">
        <div style="width:39%;background:#e11d48" title="Ransomware & Extortion (39%)"></div>
        <div style="width:28%;background:#38bdf8" title="State-Sponsored Espionage / Edge (28%)"></div>
        <div style="width:22%;background:#f59e0b" title="Cloud / Identity / Social Eng (22%)"></div>
        <div style="width:11%;background:#a855f7" title="Zero-Day / Supply Chain (11%)"></div>
      </div>
      <div class="br-vec-legend">
        <div><span class="br-dot" style="background:#e11d48"></span>Ransomware / Extortion (39%)</div>
        <div><span class="br-dot" style="background:#38bdf8"></span>State Espionage / Edge (28%)</div>
        <div><span class="br-dot" style="background:#f59e0b"></span>Cloud / Identity / MFA (22%)</div>
        <div><span class="br-dot" style="background:#a855f7"></span>Zero-Day / Supply Chain (11%)</div>
      </div>
      <p style="margin:1rem 0 0;font-size:.76rem;color:#94a3b8;line-height:1.45">
        <strong style="color:#f8fafc">Defender Note:</strong> Over 60% of confirmed high-impact breaches relied on either unpatched edge/file-transfer appliances or compromised identity credentials without phishing-resistant MFA.
      </p>
    </div>
  </div>

  <!-- Industry Direct Links & Search -->
  <div class="br-filter-bar">
    <div class="br-btns" id="br-ind-btns">
      <a href="#all" class="br-btn active" data-ind="all">ALL INDUSTRIES</a>
      <a href="#government" class="br-btn" data-ind="government">GOVERNMENT</a>
      <a href="#finance" class="br-btn" data-ind="finance">FINANCE</a>
      <a href="#banking" class="br-btn" data-ind="banking">BANKING</a>
      <a href="#healthcare" class="br-btn" data-ind="healthcare">HEALTHCARE</a>
      <a href="#telecoms" class="br-btn" data-ind="telecoms">TELECOMS</a>
      <a href="#insurance" class="br-btn" data-ind="insurance">INSURANCE</a>
      <a href="#retail" class="br-btn" data-ind="retail">RETAIL &amp; HOSPITALITY</a>
      <a href="#tech" class="br-btn" data-ind="tech">TECH &amp; SAAS</a>
      <a href="#energy" class="br-btn" data-ind="energy">ENERGY &amp; INFRA</a>
      <a href="#legal" class="br-btn" data-ind="legal">LEGAL</a>
    </div>
    <input id="br-search" class="br-search" type="text" placeholder="Search org, actor, or vector...">
  </div>

  <!-- Breach Cards Grid -->
  <div class="br-grid" id="br-grid"></div>
</div>

<script>
const breaches = {{ site.data.breaches_2026 | jsonify }};

const indOrder=[
  ["government","Government"],["finance","Finance"],["banking","Banking"],
  ["healthcare","Healthcare"],["telecoms","Telecoms"],["insurance","Insurance"],
  ["retail","Retail & Hosp."],["tech","Tech & SaaS"],["energy","Energy & Infra"],["legal","Legal"]
];

let activeInd="all";

function renderIndChart(){
  const wrap=document.getElementById("br-ind-chart");
  wrap.innerHTML="";
  const maxVal=Math.max(...indOrder.map(([k])=>breaches.filter(b=>b.ind===k).length));
  indOrder.forEach(([key,label])=>{
    const cnt=breaches.filter(b=>b.ind===key).length;
    const pct=Math.round((cnt/maxVal)*100);
    const row=document.createElement("div");
    row.className="br-bar-row";
    row.onclick=()=>setIndustry(key);
    row.innerHTML=`<div class="br-bar-lbl">${label}</div><div class="br-bar-track"><div class="br-bar-fill" style="width:${pct}%"></div></div><div class="br-bar-num">${cnt}</div>`;
    wrap.appendChild(row);
  });
}

function renderBreaches(){
  const q=(document.getElementById("br-search").value||"").toLowerCase();
  const list=breaches.filter(b=>{
    if(activeInd!=="all" && b.ind!==activeInd) return false;
    if(q && !`${b.org} ${b.actor} ${b.vec} ${b.indLabel} ${b.summary}`.toLowerCase().includes(q)) return false;
    return true;
  });
  document.getElementById("kpi-total").textContent=breaches.length;
  document.getElementById("br-status").textContent=`SHOWING ${list.length} OF ${breaches.length} CONFIRMED BREACHES`;
  const grid=document.getElementById("br-grid");
  grid.innerHTML="";
  list.forEach(b=>{
    const card=document.createElement("div");
    card.className="br-card";
    card.innerHTML=`
      <div>
        <div class="br-card-top">
          <h3 class="br-org">${b.org}</h3>
          <span class="br-date">${b.date}</span>
        </div>
        <div class="br-tags">
          <span class="br-tag t-ind">${b.indLabel}</span>
          <span class="br-tag t-vec">${b.vec}</span>
        </div>
        <p class="br-summary">${b.summary}</p>
        <div class="br-impact">IMPACT: ${b.impact}</div>
      </div>
      <div class="br-links">
        <span>ACTOR: <a class="br-link-actor" href="${b.actorUrl}" target="_blank" rel="noopener noreferrer">${b.actor} ↗</a></span>
        <a class="br-link-info" href="${b.infoUrl}" target="_blank" rel="noopener noreferrer">INCIDENT REPORT ↗</a>
      </div>`;
    grid.appendChild(card);
  });
}

function setIndustry(ind){
  activeInd=ind;
  document.querySelectorAll("#br-ind-btns .br-btn").forEach(btn=>{
    btn.classList.toggle("active",btn.dataset.ind===ind);
  });
  renderBreaches();
}

document.querySelectorAll("#br-ind-btns .br-btn").forEach(btn=>{
  btn.addEventListener("click",e=>{
    e.preventDefault();
    history.replaceState(null,"","#"+btn.dataset.ind);
    setIndustry(btn.dataset.ind);
  });
});

document.getElementById("br-search").addEventListener("input",renderBreaches);

const hashInd=(location.hash||"").replace("#","").toLowerCase();
if(hashInd && indOrder.some(([k])=>k===hashInd)){ activeInd=hashInd; }

renderIndChart();
setIndustry(activeInd);
</script>
