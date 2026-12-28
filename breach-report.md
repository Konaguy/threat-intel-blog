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
      <h1 class="br-title">THE <span>BREACH REPORT</span> // CONFIRMED INCIDENTS</h1>
      <p class="br-sub">Verified cyber attacks indexed by industry, threat actor attribution, attack vector, and operational impact</p>
    </div>
    <div id="br-status" style="font-family:'JetBrains Mono',monospace;font-size:.78rem;color:#38bdf8">SHOWING 18 CONFIRMED BREACHES</div>
  </div>

  <!-- Executive Telemetry KPI Cards -->
  <div class="br-kpis">
    <div class="br-kpi"><div class="br-kpi-val" id="kpi-total">18</div><div class="br-kpi-lbl">Confirmed Breaches</div></div>
    <div class="br-kpi cyan"><div class="br-kpi-val">9</div><div class="br-kpi-lbl">Industries Tracked</div></div>
    <div class="br-kpi rose"><div class="br-kpi-val">11</div><div class="br-kpi-lbl">Attributed Threat Actors</div></div>
    <div class="br-kpi amber"><div class="br-kpi-val">950M+</div><div class="br-kpi-lbl">Est. Records Impacted</div></div>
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
    </div>
    <input id="br-search" class="br-search" type="text" placeholder="Search org, actor, or vector...">
  </div>

  <!-- Breach Cards Grid -->
  <div class="br-grid" id="br-grid"></div>
</div>

<script>
const breaches=[
  {org:"Change Healthcare (UnitedHealth)",date:"Feb 2024",ind:"healthcare",indLabel:"Healthcare",actor:"ALPHV / BlackCat",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/details/win.blackcat",vec:"Compromised Citrix Portal (No MFA)",impact:"100M+ individuals affected; nationwide U.S. pharmacy & claims disruption; $22M ransom paid.",summary:"Attackers accessed a Citrix remote access server lacking MFA, moved laterally for nine days, exfiltrated massive volumes of PHI/billing data, and deployed ransomware across core clearinghouse systems.",infoUrl:"https://en.wikipedia.org/wiki/2024_Change_Healthcare_ransomware_attack"},
  {org:"Ascension Health",date:"May 2024",ind:"healthcare",indLabel:"Healthcare",actor:"Black Basta",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/details/win.blackbasta",vec:"Malicious File / Endpoint Compromise",impact:"140+ hospitals disrupted; EHR systems offline for weeks; 5.6M patients' data exposed.",summary:"A ransomware intrusion forced one of the largest U.S. non-profit health systems to divert ambulances, revert to paper charting, and rebuild core clinical and electronic health record infrastructure.",infoUrl:"https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html"},
  {org:"U.S. Telecom Core Networks (Salt Typhoon)",date:"Oct 2024",ind:"telecoms",indLabel:"Telecoms",actor:"Salt Typhoon (Earth Estries)",actorUrl:"https://attack.mitre.org/groups/G1045/",vec:"Edge Router & Core Network Exploits",impact:"Major U.S. carriers penetrated; lawful-intercept & call metadata accessed.",summary:"State-sponsored operators compromised core routing infrastructure across major U.S. telecom providers, maintaining persistent access to call records, unencrypted communications, and CALEA wiretap portals.",infoUrl:"https://www.cisa.gov/news-events/cybersecurity-advisories"},
  {org:"AT&T (Snowflake Cloud Intrusion)",date:"Apr 2024",ind:"telecoms",indLabel:"Telecoms",actor:"ShinyHunters (UNC5537)",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/actor/shinyhunters",vec:"Stolen Cloud Credentials (No MFA)",impact:"109M customer accounts; 6 months of call and text metadata exfiltrated.",summary:"Threat actors used infostealer-harvested credentials to log into a third-party Snowflake cloud workspace lacking MFA, downloading massive call and SMS metadata logs.",infoUrl:"https://en.wikipedia.org/wiki/2024_Snowflake_data_breach"},
  {org:"Kyivstar Telecom",date:"Dec 2023",ind:"telecoms",indLabel:"Telecoms",actor:"Sandworm (APT44)",actorUrl:"https://attack.mitre.org/groups/G0034/",vec:"Active Directory & Destructive Wiper",impact:"24M mobile & internet subscribers knocked offline across Ukraine.",summary:"Russian GRU operators spent months inside Kyivstar's corporate network before wiping thousands of virtual servers and workstations, disrupting mobile service and air-raid alert systems.",infoUrl:"https://en.wikipedia.org/wiki/Kyivstar_cyberattack"},
  {org:"ICBC Financial Services",date:"Nov 2023",ind:"banking",indLabel:"Banking",actor:"LockBit",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/details/win.lockbit",vec:"Citrix Bleed (CVE-2023-4966)",impact:"Disrupted U.S. Treasury market settlements; trades routed manually via USB.",summary:"Ransomware affiliates exploited an unpatched Citrix NetScaler appliance at the U.S. broker-dealer arm of the world's largest bank, forcing emergency manual clearing of U.S. Treasury trades.",infoUrl:"https://en.wikipedia.org/wiki/LockBit"},
  {org:"Evolve Bank & Trust",date:"Jun 2024",ind:"banking",indLabel:"Banking",actor:"LockBit",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/details/win.lockbit",vec:"Ransomware & Data Extortion",impact:"7.6M individuals exposed; downstream FinTech partner data leaked.",summary:"LockBit exfiltrated 33TB of sensitive banking records, SSNs, and account numbers from the Banking-as-a-Service provider, impacting dozens of partner fintech platforms.",infoUrl:"https://www.bleepingcomputer.com/news/security/"},
  {org:"LoanDepot",date:"Jan 2024",ind:"finance",indLabel:"Finance",actor:"ALPHV / BlackCat",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/details/win.blackcat",vec:"Ransomware Encryption & Theft",impact:"16.9M customers' PII/financial data stolen; mortgage portals frozen.",summary:"A major U.S. non-bank mortgage lender was forced to take customer payment and loan origination systems offline after attackers encrypted internal systems and exfiltrated sensitive borrower records.",infoUrl:"https://www.sec.gov/edgar/searchedgar/companysearch"},
  {org:"ION Markets",date:"Jan 2023",ind:"finance",indLabel:"Finance",actor:"LockBit",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/details/win.lockbit",vec:"VMware / Server Ransomware",impact:"40+ global financial institutions forced to process derivatives trades manually.",summary:"Ransomware encrypted ION Cleared Derivatives servers, halting automated clearing and settlement workflows across major European and U.S. banks and brokerages.",infoUrl:"https://en.wikipedia.org/wiki/LockBit"},
  {org:"SolarWinds / U.S. Federal Agencies",date:"Dec 2020",ind:"government",indLabel:"Government",actor:"Midnight Blizzard (APT29)",actorUrl:"https://attack.mitre.org/groups/G0016/",vec:"Software Supply Chain (SUNBURST)",impact:"9 U.S. federal agencies (Treasury, Commerce, DHS) & 100+ private firms breached.",summary:"Russian SVR operators inserted a trojanized DLL into SolarWinds Orion software updates, gaining stealthy long-term espionage access across government and Fortune 500 networks.",infoUrl:"https://en.wikipedia.org/wiki/2020_United_States_federal_government_data_breach"},
  {org:"U.S. Critical Infrastructure Pre-Positioning",date:"Feb 2024",ind:"government",indLabel:"Government",actor:"Volt Typhoon (Vanguard Panda)",actorUrl:"https://attack.mitre.org/groups/G1017/",vec:"SOHO Edge Routers & Living-off-the-Land",impact:"Multi-year stealth persistence in U.S. municipal water, energy & transit.",summary:"CISA, FBI, and NSA confirmed state-sponsored operators compromised end-of-life edge routers and used built-in Windows admin tools to pre-position for potential disruptive attacks.",infoUrl:"https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a"},
  {org:"U.S. State & Commerce Dept (Exchange Online)",date:"Jul 2023",ind:"government",indLabel:"Government",actor:"Storm-0558",actorUrl:"https://www.cisa.gov/resources-tools/resources/cyber-safety-review-board-report-summer-2023-microsoft-exchange-online-intrusion",vec:"Forged MSA Signing Key / Cloud Token",impact:"25 organizations including U.S. State & Commerce Dept executive email accessed.",summary:"Attackers acquired a legacy Microsoft consumer signing key from a crash dump and forged authentication tokens to read Exchange Online mailboxes of senior U.S. officials.",infoUrl:"https://www.cisa.gov/resources-tools/resources/cyber-safety-review-board-report-summer-2023-microsoft-exchange-online-intrusion"},
  {org:"Prudential Financial",date:"Feb 2024",ind:"insurance",indLabel:"Insurance",actor:"ALPHV / BlackCat",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/details/win.blackcat",vec:"Identity / Network Intrusion",impact:"2.5M individuals' PII, driver's licenses, and employee records exfiltrated.",summary:"Threat actors gained unauthorized access to administrative and user data repositories at the Fortune 500 insurer, exfiltrating sensitive personal information before containment.",infoUrl:"https://www.sec.gov/edgar/searchedgar/companysearch"},
  {org:"Aflac (Insurance Sector Campaign)",date:"Jun 2025",ind:"insurance",indLabel:"Insurance",actor:"Scattered Spider (UNC3944)",actorUrl:"https://attack.mitre.org/groups/G1015/",vec:"Helpdesk Social Engineering & MFA Bypass",impact:"Confirmed unauthorized network access targeting claims, health, and SSN files.",summary:"Part of a coordinated wave targeting major U.S. insurers, attackers used voice phishing and IT helpdesk social engineering to bypass identity controls and access customer files.",infoUrl:"https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a"},
  {org:"MGM Resorts International",date:"Sep 2023",ind:"retail",indLabel:"Retail & Hospitality",actor:"Scattered Spider (UNC3944)",actorUrl:"https://attack.mitre.org/groups/G1015/",vec:"Helpdesk Social Engineering (Okta)",impact:"$100M+ financial impact; Las Vegas hotels, digital keys, and slot machines halted.",summary:"Attackers impersonated an employee on a 10-minute call to the IT helpdesk to reset Okta MFA, then deployed ALPHV ransomware across VMware ESXi hypervisors.",infoUrl:"https://en.wikipedia.org/wiki/2023_MGM_Resorts_cyberattack"},
  {org:"Ticketmaster / Live Nation",date:"May 2024",ind:"retail",indLabel:"Retail & Hospitality",actor:"ShinyHunters (UNC5537)",actorUrl:"https://malpedia.caad.fkie.fraunhofer.de/actor/shinyhunters",vec:"Compromised Snowflake Cloud Account",impact:"560M customer records (names, emails, partial payment data) stolen.",summary:"Attackers accessed a third-party cloud database environment using stolen credentials without MFA, exfiltrating 1.3TB of global ticketing customer data for extortion.",infoUrl:"https://en.wikipedia.org/wiki/2024_Snowflake_data_breach"},
  {org:"Microsoft Corporate Email",date:"Jan 2024",ind:"tech",indLabel:"Tech & SaaS",actor:"Midnight Blizzard (APT29)",actorUrl:"https://attack.mitre.org/groups/G0016/",vec:"Password Spray & OAuth App Abuse",impact:"Senior leadership, cybersecurity, and legal email accounts & source repos accessed.",summary:"APT29 password-sprayed a legacy non-production test tenant lacking MFA, then leveraged elevated OAuth app permissions to pivot into corporate Exchange Online mailboxes.",infoUrl:"https://msrc.microsoft.com/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard/"},
  {org:"MOVEit Transfer Mass Exploitation",date:"May 2023",ind:"tech",indLabel:"Tech & SaaS",actor:"Cl0p (TA505)",actorUrl:"https://attack.mitre.org/software/S0611/",vec:"Zero-Day SQL Injection (CVE-2023-34362)",impact:"2,700+ organizations & 90M+ individuals impacted globally across all sectors.",summary:"Cl0p weaponized a zero-day SQL injection flaw in Progress MOVEit Transfer to deploy the LEMURLOOT web shell and mass-exfiltrate sensitive files worldwide.",infoUrl:"https://en.wikipedia.org/wiki/2023_MOVEit_data_breach"},
  {org:"Colonial Pipeline",date:"May 2021",ind:"energy",indLabel:"Energy & Infra",actor:"DarkSide",actorUrl:"https://attack.mitre.org/software/S0671/",vec:"Compromised Legacy VPN (No MFA)",impact:"Halted 45% of U.S. East Coast fuel supply for 6 days; $4.4M ransom paid.",summary:"Attackers logged into an inactive VPN account using a leaked password with no MFA, stole 100GB of data, and encrypted billing systems, forcing a precautionary pipeline shutdown.",infoUrl:"https://en.wikipedia.org/wiki/Colonial_Pipeline_ransomware_attack"}
];

const indOrder=[
  ["government","Government"],["finance","Finance"],["banking","Banking"],
  ["healthcare","Healthcare"],["telecoms","Telecoms"],["insurance","Insurance"],
  ["retail","Retail & Hosp."],["tech","Tech & SaaS"],["energy","Energy & Infra"]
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
