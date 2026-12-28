---
layout: default
title: Global Threat Heat Map
permalink: /threat-map/
---
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js" integrity="sha384-cCVCZkAjYNxaYKbM8lsArLznDF/SvMFr1jcZrvOpSTCa0W40ZAdLzHCEulnUa5i7" crossorigin="anonymous" referrerpolicy="no-referrer"></script>
<style>
.tmap-wrapper{background:#090b10;color:#e2e8f0;border:1px solid #1e293b;border-top:3px solid #e11d48;border-radius:8px;padding:1.5rem;margin:1.5rem 0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.45)}
.tmap-header{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:1rem;border-bottom:1px solid #1e293b;padding-bottom:1rem;margin-bottom:1rem}
.tmap-title{margin:0;font-family:'JetBrains Mono','Fira Code',monospace;font-size:1.4rem;letter-spacing:.08em;color:#f8fafc}.tmap-title span{color:#e11d48}
.tmap-subtitle{margin:.25rem 0 0;font-size:.85rem;color:#94a3b8}
.os-controls,.continent-controls{display:flex;flex-wrap:wrap;gap:.45rem;align-items:center}
.continent-bar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.75rem;margin-bottom:1.15rem;padding:.65rem .85rem;background:#0f141e;border:1px solid #1e293b;border-radius:6px}
.bar-label{font-family:monospace;font-size:.72rem;letter-spacing:.12em;color:#94a3b8;margin-right:.35rem}
.os-btn,.cont-btn{background:#111827;color:#cbd5e1;border:1px solid #334155;padding:.45rem .85rem;border-radius:4px;font-family:'JetBrains Mono',monospace;font-size:.76rem;letter-spacing:.06em;cursor:pointer;transition:all .15s ease}
.os-btn:hover,.cont-btn:hover{border-color:#e11d48;color:#fff}
.os-btn.active{background:#e11d48;border-color:#e11d48;color:#fff;box-shadow:0 0 12px rgba(225,29,72,.45)}
.cont-btn.active{background:#1e293b;border-color:#38bdf8;color:#38bdf8}
.back-btn{display:none;background:rgba(225,29,72,.15);color:#fca5a5;border:1px solid #e11d48;padding:.4rem .8rem;border-radius:4px;font-family:'JetBrains Mono',monospace;font-size:.75rem;cursor:pointer}.back-btn:hover{background:#e11d48;color:#fff}
.kpi-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:.85rem;margin-bottom:1.15rem}
.kpi-card{background:#0f141e;border:1px solid #1e293b;border-left:3px solid #e11d48;border-radius:5px;padding:.8rem 1rem}
.kpi-label{font-family:monospace;font-size:.7rem;text-transform:uppercase;letter-spacing:.1em;color:#94a3b8}
.kpi-value{font-family:'JetBrains Mono',monospace;font-size:1.35rem;font-weight:700;color:#f8fafc;margin-top:.2rem}
#global-vuln-map{width:100%;height:500px;background:#090b10;border:1px solid #1e293b;border-radius:6px}
.inspector-panel{margin-top:1.15rem;background:#0f141e;border:1px solid #1e293b;border-radius:6px;padding:1rem 1.25rem;display:grid;grid-template-columns:1.2fr 1fr;gap:1.25rem}
.inspector-panel h3{margin:0 0 .5rem;font-family:'JetBrains Mono',monospace;font-size:1rem;color:#f8fafc}
.os-bar-row{display:flex;align-items:center;gap:.75rem;margin:.45rem 0;font-size:.85rem}
.os-bar-label{width:70px;font-family:monospace;color:#cbd5e1}.os-bar-track{flex:1;height:8px;background:#1e293b;border-radius:4px;overflow:hidden}.os-bar-fill{height:100%;border-radius:4px}.os-bar-num{width:65px;text-align:right;font-family:monospace;color:#f8fafc}
.drilldown-table-wrap{margin-top:1.15rem;background:#0f141e;border:1px solid #1e293b;border-radius:6px;padding:1rem 1.25rem;overflow-x:auto}
.drilldown-table-wrap h3{margin:0 0 .75rem;font-family:'JetBrains Mono',monospace;font-size:.95rem;color:#38bdf8;letter-spacing:.06em}
.regional-table{width:100%;border-collapse:collapse;font-size:.82rem;font-family:'JetBrains Mono',monospace}
.regional-table th{text-align:left;padding:.55rem .65rem;border-bottom:1px solid #334155;color:#94a3b8;font-size:.72rem;text-transform:uppercase}
.regional-table td{padding:.5rem .65rem;border-bottom:1px solid #1e293b;color:#e2e8f0}
.regional-table tbody tr{cursor:pointer;transition:background .12s ease}.regional-table tbody tr:hover{background:rgba(225,29,72,.12)}
.tmap-footnote{margin-top:1rem;font-size:.75rem;color:#64748b;font-family:monospace}
@media(max-width:768px){.inspector-panel{grid-template-columns:1fr}#global-vuln-map{height:360px}}
</style>
<div class="tmap-wrapper">
  <div class="tmap-header">
    <div><h1 class="tmap-title">GLOBAL VULNERABILITY <span>HEAT MAP</span></h1><p class="tmap-subtitle">Click any country to drill down into its continent &amp; inspect Windows, macOS, and Linux exposure</p></div>
    <div class="os-controls"><button class="os-btn active" data-os="all">ALL OS</button><button class="os-btn" data-os="windows">WINDOWS</button><button class="os-btn" data-os="mac">MACOS</button><button class="os-btn" data-os="linux">LINUX</button></div>
  </div>
  <div class="continent-bar">
    <div class="continent-controls"><span class="bar-label">REGION //</span><button class="cont-btn active" data-continent="world">GLOBAL</button><button class="cont-btn" data-continent="north america">NORTH AMERICA</button><button class="cont-btn" data-continent="south america">SOUTH AMERICA</button><button class="cont-btn" data-continent="europe">EUROPE</button><button class="cont-btn" data-continent="africa">AFRICA</button><button class="cont-btn" data-continent="middle east">MIDDLE EAST</button><button class="cont-btn" data-continent="asia">ASIA</button><button class="cont-btn" data-continent="oceania">OCEANIA</button></div>
    <button class="back-btn" id="back-to-global">← BACK TO GLOBAL</button>
  </div>
  <div class="kpi-grid">
    <div class="kpi-card"><div class="kpi-label">Active Scope</div><div class="kpi-value" id="kpi-scope">GLOBAL</div></div>
    <div class="kpi-card"><div class="kpi-label">Active OS Filter</div><div class="kpi-value" id="kpi-filter">ALL OS</div></div>
    <div class="kpi-card"><div class="kpi-label">Tracked Exposures</div><div class="kpi-value" id="kpi-total">--</div></div>
    <div class="kpi-card"><div class="kpi-label">Highest Exposure</div><div class="kpi-value" id="kpi-top-country">--</div></div>
  </div>
  <div id="global-vuln-map"></div>
  <div class="inspector-panel">
    <div><h3 id="insp-country">SELECT A COUNTRY ON THE MAP</h3><p id="insp-summary" style="margin:0;font-size:.88rem;color:#94a3b8">Click any country to drill into its continent and inspect Windows, macOS, and Linux telemetry.</p><p id="insp-cves" style="margin:.75rem 0 0;font-family:monospace;font-size:.8rem;color:#fca5a5"></p></div>
    <div>
      <div class="os-bar-row"><span class="os-bar-label">WINDOWS</span><div class="os-bar-track"><div id="bar-win" class="os-bar-fill" style="width:0%;background:#38bdf8"></div></div><span class="os-bar-num" id="num-win">0</span></div>
      <div class="os-bar-row"><span class="os-bar-label">MACOS</span><div class="os-bar-track"><div id="bar-mac" class="os-bar-fill" style="width:0%;background:#a78bfa"></div></div><span class="os-bar-num" id="num-mac">0</span></div>
      <div class="os-bar-row"><span class="os-bar-label">LINUX</span><div class="os-bar-track"><div id="bar-lin" class="os-bar-fill" style="width:0%;background:#e11d48"></div></div><span class="os-bar-num" id="num-lin">0</span></div>
    </div>
  </div>
  <div class="drilldown-table-wrap"><h3 id="leaderboard-title">GLOBAL TOP EXPOSED COUNTRIES // CLICK A ROW TO INSPECT</h3><table class="regional-table"><thead><tr><th>Country</th><th>Continent</th><th>Windows</th><th>macOS</th><th>Linux</th><th>Total</th><th>Top Active CVEs</th></tr></thead><tbody id="leaderboard-body"></tbody></table></div>
  <div class="drilldown-table-wrap" id="apt-section">
    <h3 id="apt-title" style="color:#fb7185">GLOBAL ACTIVE APT GROUPS // CLICK A CONTINENT TO FILTER</h3>
    <table class="regional-table">
      <thead>
        <tr>
          <th>APT Group (Aliases)</th>
          <th>Nexus</th>
          <th>Continent</th>
          <th>Target OS / Surface</th>
          <th>Primary TTPs (MITRE ATT&amp;CK)</th>
          <th>Key Sectors</th>
        </tr>
      </thead>
      <tbody id="apt-tbody"></tbody>
    </table>
  </div>
  <div class="drilldown-table-wrap" id="industry-section">
    <h3 id="industry-title" style="color:#f59e0b">TARGETED INDUSTRIES &amp; DOCUMENTED APT SUCCESSES // CLICK A CONTINENT TO FILTER</h3>
    <table class="regional-table">
      <thead>
        <tr>
          <th>Industry Sector</th>
          <th>Primary APT Groups</th>
          <th>Continent</th>
          <th>Attack Vector / Entry</th>
          <th>Documented Operational Successes &amp; Impact</th>
        </tr>
      </thead>
      <tbody id="industry-tbody"></tbody>
    </table>
  </div>
  <div class="tmap-footnote">// TELEMETRY MODEL: Regional exposure weighted by OS footprint &amp; active CISA KEV / NVD exploit density across 50+ countries.</div>
</div>
<script>
const vulnData=[
{iso:"USA",name:"United States",continent:"north america",windows:4820,mac:1940,linux:3650,cves:"CVE-2026-156442, CVE-2026-145459, CVE-2026-138442"},
{iso:"CAN",name:"Canada",continent:"north america",windows:1760,mac:740,linux:1290,cves:"CVE-2026-146888, CVE-2026-145459"},
{iso:"MEX",name:"Mexico",continent:"north america",windows:1320,mac:240,linux:760,cves:"CVE-2026-152070, CVE-2026-156442"},
{iso:"CRI",name:"Costa Rica",continent:"north america",windows:410,mac:110,linux:290,cves:"CVE-2026-146859, CVE-2026-152070"},
{iso:"BRA",name:"Brazil",continent:"south america",windows:2290,mac:320,linux:1410,cves:"CVE-2026-152070, CVE-2026-156441"},
{iso:"ARG",name:"Argentina",continent:"south america",windows:940,mac:180,linux:620,cves:"CVE-2026-146868, CVE-2026-152079"},
{iso:"COL",name:"Colombia",continent:"south america",windows:860,mac:150,linux:540,cves:"CVE-2026-156442, CVE-2026-144980"},
{iso:"CHL",name:"Chile",continent:"south america",windows:790,mac:210,linux:580,cves:"CVE-2026-138442, CVE-2026-145459"},
{iso:"PER",name:"Peru",continent:"south america",windows:620,mac:110,linux:390,cves:"CVE-2026-152070, CVE-2026-146857"},
{iso:"DEU",name:"Germany",continent:"europe",windows:2490,mac:790,linux:2150,cves:"CVE-2026-146879, CVE-2026-152070, CVE-2026-125615"},
{iso:"GBR",name:"United Kingdom",continent:"europe",windows:2380,mac:980,linux:1840,cves:"CVE-2026-145459, CVE-2026-146888, CVE-2026-138442"},
{iso:"FRA",name:"France",continent:"europe",windows:1890,mac:680,linux:1520,cves:"CVE-2026-156442, CVE-2026-146868"},
{iso:"RUS",name:"Russia",continent:"europe",windows:2640,mac:290,linux:1980,cves:"CVE-2026-152079, CVE-2026-146859"},
{iso:"NLD",name:"Netherlands",continent:"europe",windows:1380,mac:540,linux:1620,cves:"CVE-2026-138442, CVE-2026-156441"},
{iso:"ITA",name:"Italy",continent:"europe",windows:1540,mac:490,linux:1120,cves:"CVE-2026-146857, CVE-2026-152070"},
{iso:"ESP",name:"Spain",continent:"europe",windows:1410,mac:460,linux:980,cves:"CVE-2026-146888, CVE-2026-155117"},
{iso:"POL",name:"Poland",continent:"europe",windows:1210,mac:280,linux:940,cves:"CVE-2026-152079, CVE-2026-155112"},
{iso:"SWE",name:"Sweden",continent:"europe",windows:860,mac:420,linux:890,cves:"CVE-2026-145459, CVE-2026-138442"},
{iso:"CHE",name:"Switzerland",continent:"europe",windows:890,mac:470,linux:910,cves:"CVE-2026-156442, CVE-2026-146879"},
{iso:"UKR",name:"Ukraine",continent:"europe",windows:1150,mac:220,linux:840,cves:"CVE-2026-152079, CVE-2026-146888"},
{iso:"ZAF",name:"South Africa",continent:"africa",windows:1180,mac:260,linux:840,cves:"CVE-2026-146868, CVE-2026-155111"},
{iso:"NGA",name:"Nigeria",continent:"africa",windows:1420,mac:190,linux:790,cves:"CVE-2026-152070, CVE-2026-156442"},
{iso:"EGY",name:"Egypt",continent:"africa",windows:1260,mac:180,linux:740,cves:"CVE-2026-152079, CVE-2026-146888"},
{iso:"KEN",name:"Kenya",continent:"africa",windows:890,mac:165,linux:610,cves:"CVE-2026-138442, CVE-2026-145459"},
{iso:"MAR",name:"Morocco",continent:"africa",windows:820,mac:150,linux:540,cves:"CVE-2026-146879, CVE-2026-152070"},
{iso:"DZA",name:"Algeria",continent:"africa",windows:740,mac:110,linux:460,cves:"CVE-2026-156441, CVE-2026-146859"},
{iso:"GHA",name:"Ghana",continent:"africa",windows:610,mac:105,linux:380,cves:"CVE-2026-152070, CVE-2026-155117"},
{iso:"ETH",name:"Ethiopia",continent:"africa",windows:580,mac:85,linux:340,cves:"CVE-2026-146857, CVE-2026-152079"},
{iso:"TUN",name:"Tunisia",continent:"africa",windows:520,mac:115,linux:370,cves:"CVE-2026-146868, CVE-2026-144980"},
{iso:"TZA",name:"Tanzania",continent:"africa",windows:490,mac:80,linux:310,cves:"CVE-2026-152070, CVE-2026-155112"},
{iso:"AGO",name:"Angola",continent:"africa",windows:460,mac:75,linux:290,cves:"CVE-2026-156442, CVE-2026-146859"},
{iso:"SEN",name:"Senegal",continent:"africa",windows:390,mac:70,linux:260,cves:"CVE-2026-146888, CVE-2026-152070"},
{iso:"CHN",name:"China",continent:"asia",windows:4310,mac:820,linux:3190,cves:"CVE-2026-156441, CVE-2026-152079, CVE-2026-146888"},
{iso:"IND",name:"India",continent:"asia",windows:3120,mac:410,linux:2280,cves:"CVE-2026-152079, CVE-2026-144980"},
{iso:"JPN",name:"Japan",continent:"asia",windows:2140,mac:860,linux:1490,cves:"CVE-2026-125615, CVE-2026-144980"},
{iso:"KOR",name:"South Korea",continent:"asia",windows:1950,mac:610,linux:1380,cves:"CVE-2026-125615, CVE-2026-156442"},
{iso:"IDN",name:"Indonesia",continent:"asia",windows:1780,mac:240,linux:1120,cves:"CVE-2026-152070, CVE-2026-146888"},
{iso:"VNM",name:"Vietnam",continent:"asia",windows:1520,mac:210,linux:980,cves:"CVE-2026-152079, CVE-2026-146879"},
{iso:"TUR",name:"Turkey",continent:"middle east",windows:1390,mac:260,linux:870,cves:"CVE-2026-152070, CVE-2026-146859"},
{iso:"SGP",name:"Singapore",continent:"asia",windows:1120,mac:480,linux:1340,cves:"CVE-2026-145459, CVE-2026-152079"},
{iso:"TWN",name:"Taiwan",continent:"asia",windows:1290,mac:390,linux:1080,cves:"CVE-2026-156442, CVE-2026-138442"},
{iso:"THA",name:"Thailand",continent:"asia",windows:1180,mac:230,linux:760,cves:"CVE-2026-146868, CVE-2026-152070"},
{iso:"PHL",name:"Philippines",continent:"asia",windows:1140,mac:195,linux:690,cves:"CVE-2026-152079, CVE-2026-155117"},
{iso:"MYS",name:"Malaysia",continent:"asia",windows:980,mac:260,linux:720,cves:"CVE-2026-138442, CVE-2026-146857"},
{iso:"SAU",name:"Saudi Arabia",continent:"middle east",windows:1060,mac:310,linux:820,cves:"CVE-2026-145459, CVE-2026-156441"},
{iso:"ARE",name:"United Arab Emirates",continent:"middle east",windows:910,mac:390,linux:840,cves:"CVE-2026-138442, CVE-2026-145459"},
{iso:"ISR",name:"Israel",continent:"middle east",windows:820,mac:380,linux:1050,cves:"CVE-2026-138442, CVE-2026-152079"},
{iso:"PAK",name:"Pakistan",continent:"asia",windows:1090,mac:130,linux:640,cves:"CVE-2026-152070, CVE-2026-146859"},
{iso:"KAZ",name:"Kazakhstan",continent:"asia",windows:680,mac:120,linux:490,cves:"CVE-2026-152079, CVE-2026-155111"},
{iso:"QAT",name:"Qatar",continent:"middle east",windows:780,mac:320,linux:690,cves:"CVE-2026-145459, CVE-2026-138442"},
{iso:"KWT",name:"Kuwait",continent:"middle east",windows:690,mac:240,linux:540,cves:"CVE-2026-152079, CVE-2026-146888"},
{iso:"OMN",name:"Oman",continent:"middle east",windows:540,mac:170,linux:410,cves:"CVE-2026-152070, CVE-2026-146868"},
{iso:"JOR",name:"Jordan",continent:"middle east",windows:610,mac:160,linux:450,cves:"CVE-2026-146879, CVE-2026-156442"},
{iso:"BHR",name:"Bahrain",continent:"middle east",windows:520,mac:210,linux:430,cves:"CVE-2026-138442, CVE-2026-155117"},
{iso:"IRN",name:"Iran",continent:"middle east",windows:1480,mac:140,linux:1120,cves:"CVE-2026-152079, CVE-2026-146859"},
{iso:"IRQ",name:"Iraq",continent:"middle east",windows:760,mac:110,linux:480,cves:"CVE-2026-152070, CVE-2026-146857"},
{iso:"AUS",name:"Australia",continent:"oceania",windows:1420,mac:690,linux:1080,cves:"CVE-2026-138442, CVE-2026-145459"},
{iso:"NZL",name:"New Zealand",continent:"oceania",windows:540,mac:290,linux:430,cves:"CVE-2026-145459, CVE-2026-146888"}
];
let currentOS="all",currentContinent="world";
const linkCVEs=s=>s.replace(/CVE-\d{4}-\d{4,7}/g,m=>`<a href="https://nvd.nist.gov/vuln/detail/${m}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()" style="color:#fca5a5;text-decoration:none;border-bottom:1px dotted #fca5a5">${m}</a>`);
const getMetric=(d,os)=>os==="windows"?d.windows:os==="mac"?d.mac:os==="linux"?d.linux:d.windows+d.mac+d.linux;
function updateInspector(d){
  const t=d.windows+d.mac+d.linux;
  document.getElementById("insp-country").textContent=`${d.name.toUpperCase()} (${d.continent.toUpperCase()}) // TELEMETRY`;
  document.getElementById("insp-summary").textContent=`Total tracked exposures: ${t.toLocaleString()} across Windows, macOS, and Linux endpoints.`;
  document.getElementById("insp-cves").innerHTML=`TOP ACTIVE CVES: ${linkCVEs(d.cves)}`;
  document.getElementById("bar-win").style.width=`${(d.windows/t*100).toFixed(1)}%`;
  document.getElementById("bar-mac").style.width=`${(d.mac/t*100).toFixed(1)}%`;
  document.getElementById("bar-lin").style.width=`${(d.linux/t*100).toFixed(1)}%`;
  document.getElementById("num-win").textContent=d.windows.toLocaleString();
  document.getElementById("num-mac").textContent=d.mac.toLocaleString();
  document.getElementById("num-lin").textContent=d.linux.toLocaleString();
}
function renderLeaderboard(list){
  const sorted=[...list].sort((a,b)=>getMetric(b,currentOS)-getMetric(a,currentOS));
  const rows=currentContinent==="world"?sorted.slice(0,12):sorted;
  document.getElementById("leaderboard-title").textContent=(currentContinent==="world"?"GLOBAL TOP 12 EXPOSED COUNTRIES":`${currentContinent.toUpperCase()} DRILL-DOWN (${sorted.length} COUNTRIES)`)+" // CLICK A ROW TO INSPECT";
  const tb=document.getElementById("leaderboard-body"); tb.innerHTML="";
  rows.forEach(d=>{
    const tr=document.createElement("tr");
    tr.innerHTML=`<td style="color:#f8fafc;font-weight:600">${d.name}</td><td style="color:#94a3b8;text-transform:uppercase">${d.continent}</td><td style="color:#38bdf8">${d.windows.toLocaleString()}</td><td style="color:#c4b5fd">${d.mac.toLocaleString()}</td><td style="color:#fb7185">${d.linux.toLocaleString()}</td><td style="color:#fff;font-weight:700">${(d.windows+d.mac+d.linux).toLocaleString()}</td><td style="color:#fca5a5;font-size:.75rem">${linkCVEs(d.cves)}</td>`;
    tr.onclick=()=>updateInspector(d); tb.appendChild(tr);
  });
}
function setContinent(c){
  currentContinent=c;
  document.querySelectorAll(".cont-btn").forEach(b=>b.classList.toggle("active",b.dataset.continent===c));
  document.getElementById("back-to-global").style.display=c==="world"?"none":"inline-block";
  renderMap(currentOS,currentContinent);
}
function renderMap(os,cont){
  currentOS=os; currentContinent=cont;
  const active=cont==="world"?vulnData:vulnData.filter(d=>d.continent===cont);
  const z=active.map(d=>getMetric(d,os));
  const txt=active.map(d=>`<b>${d.name}</b> (${d.continent.toUpperCase()})<br>Total: ${(d.windows+d.mac+d.linux).toLocaleString()}<br>Windows: ${d.windows.toLocaleString()}<br>macOS: ${d.mac.toLocaleString()}<br>Linux: ${d.linux.toLocaleString()}<br>Top CVEs: ${d.cves}`);
  const maxIdx=z.indexOf(Math.max(...z));
  document.getElementById("kpi-scope").textContent=cont==="world"?"GLOBAL":cont.toUpperCase();
  document.getElementById("kpi-filter").textContent={all:"ALL OS",windows:"WINDOWS",mac:"MACOS",linux:"LINUX"}[os];
  document.getElementById("kpi-total").textContent=z.reduce((a,b)=>a+b,0).toLocaleString();
  document.getElementById("kpi-top-country").textContent=active[maxIdx]?active[maxIdx].name.toUpperCase():"--";
  const cs={all:[[0,"#1e1b24"],[.35,"#7f1d1d"],[.7,"#dc2626"],[1,"#ff2a55"]],windows:[[0,"#0c1929"],[.4,"#0369a1"],[.75,"#0ea5e9"],[1,"#38bdf8"]],mac:[[0,"#171226"],[.4,"#5b21b6"],[.75,"#8b5cf6"],[1,"#c4b5fd"]],linux:[[0,"#1f1215"],[.4,"#9f1239"],[.75,"#e11d48"],[1,"#fb7185"]]};
  const geo={bgcolor:"#090b10",showframe:false,showcoastlines:true,coastlinecolor:"#334155",showland:true,landcolor:"#111827",showocean:true,oceancolor:"#06080d",projection:{type:"natural earth"}};
  if(cont==="oceania"){geo.scope="world";geo.lonaxis={range:[105,180]};geo.lataxis={range:[-50,5]};}else if(cont==="middle east"){geo.scope="world";geo.lonaxis={range:[25,65]};geo.lataxis={range:[12,43]};}else{geo.scope=cont;}
  Plotly.newPlot("global-vuln-map",[{type:"choropleth",locationmode:"ISO-3",locations:active.map(d=>d.iso),z:z,text:txt,hoverinfo:"text",colorscale:cs[os],marker:{line:{color:"#0f172a",width:.7}},colorbar:{title:{text:"Vulns",font:{color:"#94a3b8",family:"monospace",size:11}},tickfont:{color:"#94a3b8",family:"monospace",size:10},thickness:12,len:.75}}],{margin:{t:10,b:10,l:10,r:10},paper_bgcolor:"#090b10",plot_bgcolor:"#090b10",geo:geo},{responsive:true,displayModeBar:false});
  document.getElementById("global-vuln-map").on("plotly_click",e=>{if(e&&e.points&&e.points.length){const c=active[e.points[0].pointIndex];updateInspector(c);if(currentContinent==="world")setContinent(c.continent);}});
  if(active.length)updateInspector(active[maxIdx]);
  renderLeaderboard(active);
  renderAPTs(cont);
  renderIndustrySuccess(cont);
}
document.querySelectorAll(".os-btn").forEach(b=>b.onclick=()=>{document.querySelectorAll(".os-btn").forEach(x=>x.classList.remove("active"));b.classList.add("active");renderMap(b.dataset.os,currentContinent);});
document.querySelectorAll(".cont-btn").forEach(b=>b.onclick=()=>setContinent(b.dataset.continent));
document.getElementById("back-to-global").onclick=()=>setContinent("world");

const aptData=[
{g:"Volt Typhoon (Vanguard Panda)",n:"China (State)",c:"north america",os:"Linux (Edge), Windows",ttp:"T1190 Edge exploits; T1059.001 Living-off-the-Land (PowerShell, ntdsutil, wmic)",s:"Critical Infra, Energy, Telecoms, Water"},
{g:"Midnight Blizzard (APT29)",n:"Russia (SVR)",c:"north america",os:"Windows, M365 / Entra ID",ttp:"T1110.003 Password spray; OAuth app abuse; residential proxy VPN/edge access",s:"Gov, Defense, Tech, Legal, Healthcare"},
{g:"Lazarus Group (Diamond Sleet)",n:"North Korea (RGB)",c:"north america",os:"Windows, macOS, Linux",ttp:"T1195.002 Trojanized NPM/OSS; T1566 fake recruiter lures; Mach-O & ELF backdoors",s:"Finance, Defense, Crypto, SaaS"},
{g:"Scattered Spider (UNC3944)",n:"Western / Financial",c:"north america",os:"Windows, Linux (ESXi), SaaS",ttp:"T1621 MFA fatigue & helpdesk social eng; SIM swap; T1219 RMM abuse; ESXi ransomware",s:"Insurance, Retail, Hospitality, Telecoms"},
{g:"Sandworm (APT44)",n:"Russia (GRU)",c:"europe",os:"Windows, Linux, ICS/OT",ttp:"T1190 Edge/web exploits; destructive wipers (CaddyWiper, AcidRain); T1484 GPO abuse",s:"Energy, Gov, Telecoms, Media"},
{g:"Fancy Bear (APT28)",n:"Russia (GRU)",c:"europe",os:"Windows, Email/Edge",ttp:"Rapid N-day Outlook/Roundcube exploits; T1187 NTLM relay; credential harvesting",s:"Defense, NATO/EU Ministries, Aerospace"},
{g:"Mustang Panda (Earth Preta)",n:"China (State)",c:"europe",os:"Windows, Linux",ttp:"T1566.001 Geopolitical spear-phishing; T1574.002 DLL sideloading; PlugX/ToneShell",s:"EU Governments, Diplomatic, NGOs, Maritime"},
{g:"GhostWriter (UNC1151)",n:"Belarus (State)",c:"europe",os:"Windows, Web/CMS, Cloud",ttp:"Gov portal credential phishing; CMS exploitation; coordinated info-ops",s:"Eastern European Gov, Military, Media"},
{g:"APT41 (Brass Typhoon)",n:"China (State/Dual)",c:"asia",os:"Windows, Linux",ttp:"T1190 Mass web/SQLi & edge scanning; ShadowPad, Winnti, Linux rootkits",s:"Telecoms, Healthcare, Gaming, Semiconductors"},
{g:"Kimsuky (Emerald Sleet)",n:"North Korea (RGB)",c:"asia",os:"Windows, macOS, Android",ttp:"T1566 Journalist/academic phishing; malicious browser extensions; AppleScript/BabyShark",s:"Think Tanks, Defense, Foreign Policy, Maritime"},
{g:"SideWinder (APT-C-17)",n:"India-Nexus",c:"asia",os:"Windows, Android",ttp:"T1203 Weaponized Office/RTF (MSHTML); multi-stage .NET loaders; mobile spyware",s:"Gov, Military, Maritime, Telecoms (S/SE Asia)"},
{g:"Transparent Tribe (APT36)",n:"Pakistan-Nexus",c:"asia",os:"Windows, Linux (BOSS), Android",ttp:"Malicious PDFs/LNKs dropping CrimsonRAT & Poseidon Linux ELF implants",s:"Defense, Gov, Education, Diplomatic"},
{g:"MuddyWater (Mango Sandstorm)",n:"Iran (MOIS)",c:"africa",os:"Windows, Linux",ttp:"T1219 Legitimate RMM abuse (Atera, SimpleHelp, ScreenConnect); Exchange/web N-days",s:"Telecoms, Gov, Energy, Aviation (N/E Africa)"},
{g:"BackdoorDiplomacy",n:"China-Nexus",c:"africa",os:"Windows, Linux",ttp:"T1190 Unpatched Exchange & web servers; Turian backdoor & Quarian RAT",s:"Foreign Ministries, Telecoms, Embassies"},
{g:"Earth Lusca (TAG-22)",n:"China-Nexus",c:"africa",os:"Windows, Linux",ttp:"T1189 Watering-hole attacks; N-day web exploits; Cobalt Strike & Linux SprySOCKS",s:"Gov, Telecoms, Media, FinTech"},
{g:"Lazarus Group (BlueNoroff)",n:"North Korea (RGB)",c:"africa",os:"Windows, macOS",ttp:"T1078 Targeted bank admin spear-phishing; SWIFT & interbank transfer compromise",s:"Banking, Central Banks, Finance"},
{g:"Blind Eagle (APT-C-36)",n:"South America-Nexus",c:"south america",os:"Windows",ttp:"T1566 Tax/gov spear-phishing; VBScript/PowerShell stagers; AsyncRAT, njRAT, BitRAT",s:"Finance, Gov, Energy, Manufacturing"},
{g:"Machete (APT-C-43)",n:"Spanish-Speaking",c:"south america",os:"Windows",ttp:"T1059.006 Modular Python espionage framework; GIS & military document exfiltration",s:"Military, Intelligence, Gov, Telecoms"},
{g:"Salt Typhoon (Earth Estries)",n:"China (State)",c:"south america",os:"Windows, Linux, Routers",ttp:"T1190 Network appliance & Exchange exploits; Demodex rootkit & GhostSpider",s:"Telecoms, Gov, Tech"},
{g:"Lazarus Group (BlueNoroff)",n:"North Korea (RGB)",c:"south america",os:"Windows, macOS",ttp:"Malicious ISO/DMG lures; macOS RustBucket & Windows AppleJeus implants",s:"Banking, Crypto Exchanges, FinTech"},
{g:"APT40 (Leviathan)",n:"China (MSS)",c:"oceania",os:"Windows, Linux, Edge",ttp:"T1190 Rapid N-day weaponization (hours post-PoC); T1505.003 web shells on SOHO/VPNs",s:"Defense, Maritime, Gov, Higher Ed, Health"},
{g:"Volt Typhoon (Vanguard Panda)",n:"China (State)",c:"oceania",os:"Linux (Edge), Windows",ttp:"T1003 LotL credential dumping & pre-positioning via compromised edge routers",s:"Energy, Comms, Utilities, Maritime"},
{g:"Lazarus Group (Diamond Sleet)",n:"North Korea (RGB)",c:"oceania",os:"Windows, macOS, Linux",ttp:"T1566.003 LinkedIn recruiter lures with trojanized coding assessments",s:"Aerospace, Defense, Tech, Finance"},
{g:"APT33 (Peach Sandstorm)",n:"Iran (IRGC)",c:"middle east",os:"Windows, Cloud/M365",ttp:"T1110.003 Password spray; Shamoon/StoneDrill wipers; aviation & energy spear-phishing",s:"Energy, Oil & Gas, Aviation, Defense"},
{g:"APT34 (OilRig / Hazel Sandstorm)",n:"Iran (MOIS)",c:"middle east",os:"Windows, Exchange/Web",ttp:"T1190 Exchange & web server exploits; DNS tunneling (T1071.004); SideTwist & Karkoff",s:"Gov, Telecoms, Finance, Energy, Chemical"},
{g:"MuddyWater (Mango Sandstorm)",n:"Iran (MOIS)",c:"middle east",os:"Windows, Linux",ttp:"T1219 Legitimate RMM abuse (Atera, SimpleHelp, ScreenConnect); PhonyC2 & DarkBeatC2",s:"Telecoms, Gov, Aviation, Defense"},
{g:"APT39 (Chafer)",n:"Iran (MOIS)",c:"middle east",os:"Windows, Linux",ttp:"T1505.003 Web shells on public servers; credential theft; SEAWEED & CACHEMONEY backdoors",s:"Telecoms, Travel, Hospitality, High-Tech"}
];
const aptLinks={
  "Volt Typhoon (Vanguard Panda)":"https://attack.mitre.org/groups/G1017/",
  "Midnight Blizzard (APT29)":"https://attack.mitre.org/groups/G0016/",
  "Lazarus Group (Diamond Sleet)":"https://attack.mitre.org/groups/G0032/",
  "Scattered Spider (UNC3944)":"https://attack.mitre.org/groups/G1015/",
  "Sandworm (APT44)":"https://attack.mitre.org/groups/G0034/",
  "Fancy Bear (APT28)":"https://attack.mitre.org/groups/G0007/",
  "Mustang Panda (Earth Preta)":"https://attack.mitre.org/groups/G0129/",
  "GhostWriter (UNC1151)":"https://malpedia.caad.fkie.fraunhofer.de/actor/unc1151",
  "APT41 (Brass Typhoon)":"https://attack.mitre.org/groups/G0096/",
  "Kimsuky (Emerald Sleet)":"https://attack.mitre.org/groups/G0094/",
  "SideWinder (APT-C-17)":"https://attack.mitre.org/groups/G0121/",
  "Transparent Tribe (APT36)":"https://attack.mitre.org/groups/G0134/",
  "MuddyWater (Mango Sandstorm)":"https://attack.mitre.org/groups/G0069/",
  "BackdoorDiplomacy":"https://attack.mitre.org/groups/G0135/",
  "Earth Lusca (TAG-22)":"https://attack.mitre.org/groups/G1006/",
  "Lazarus Group (BlueNoroff)":"https://attack.mitre.org/groups/G0032/",
  "Blind Eagle (APT-C-36)":"https://attack.mitre.org/groups/G0099/",
  "Machete (APT-C-43)":"https://attack.mitre.org/groups/G0095/",
  "Salt Typhoon (Earth Estries)":"https://attack.mitre.org/groups/G1045/",
  "APT40 (Leviathan)":"https://attack.mitre.org/groups/G0065/",
  "APT33 (Peach Sandstorm)":"https://attack.mitre.org/groups/G0064/",
  "APT34 (OilRig / Hazel Sandstorm)":"https://attack.mitre.org/groups/G0049/",
  "APT39 (Chafer)":"https://attack.mitre.org/groups/G0087/"
};
function renderAPTs(cont){
  const list=cont==="world"?aptData:aptData.filter(a=>a.c===cont);
  document.getElementById("apt-title").textContent=(cont==="world"?"GLOBAL ACTIVE APT GROUPS ("+list.length+" TRACKED)":cont.toUpperCase()+" ACTIVE APT GROUPS ("+list.length+" TRACKED)")+" // MITRE ATT&CK PROFILE";
  const tb=document.getElementById("apt-tbody"); tb.innerHTML="";
  list.forEach(a=>{
    const tr=document.createElement("tr");
    tr.innerHTML=`<td style="font-weight:600"><a href="${aptLinks[a.g]||'https://attack.mitre.org/groups/'}" target="_blank" rel="noopener noreferrer" style="color:#38bdf8;text-decoration:none;border-bottom:1px dotted #38bdf8">${a.g} ↗</a></td><td style="color:#fb7185">${a.n}</td><td style="color:#94a3b8;text-transform:uppercase">${a.c}</td><td style="color:#38bdf8">${a.os}</td><td style="color:#e2e8f0;font-size:.76rem">${a.ttp}</td><td style="color:#cbd5e1;font-size:.76rem">${a.s}</td>`;
    tb.appendChild(tr);
  });
}


const industryData=[
{i:"Telecommunications & ISPs",g:"Salt Typhoon, Volt Typhoon",c:"north america",v:"Edge router & core network appliance N-days (T1190); LotL persistence",s:"Compromised major U.S. telecom carriers, gaining persistent access to core routing infrastructure and lawful-intercept systems."},
{i:"Critical Infrastructure (Energy, Water, Transport)",g:"Volt Typhoon",c:"north america",v:"Compromised SOHO routers; PowerShell, wmic, ntdsutil (T1059.001)",s:"Maintained multi-year stealthy pre-positioning across U.S. energy, water, and transit networks without triggering traditional EDR."},
{i:"Insurance, Retail & Hospitality",g:"Scattered Spider (UNC3944)",c:"north america",v:"Helpdesk social engineering, MFA fatigue (T1621), SIM swap, RMM abuse",s:"Bypassed identity controls at major hospitality, insurance, and retail enterprises to encrypt VMware ESXi clusters and halt operations."},
{i:"Tech, SaaS & Government",g:"Midnight Blizzard (APT29), Lazarus",c:"north america",v:"Password spray (T1110.003), OAuth app abuse, trojanized NPM/OSS packages",s:"Accessed executive M365 email at major tech/federal-adjacent firms; compromised developer pipelines via fake recruiter coding lures."},
{i:"Energy & Telecommunications",g:"Sandworm (APT44)",c:"europe",v:"Edge/web exploits (T1190), Active Directory GPO abuse (T1484), wipers",s:"Executed the destructive Kyivstar telecom outage affecting millions and disrupted regional power grids with Industroyer2 and CaddyWiper."},
{i:"Defense, NATO & Diplomatic",g:"Fancy Bear (APT28), Mustang Panda",c:"europe",v:"Outlook/Roundcube N-days, NTLM relay (T1187), DLL sideloading (PlugX)",s:"Harvested credentials from European defense ministries and diplomatic missions for sustained geopolitical espionage."},
{i:"Government & Media",g:"GhostWriter (UNC1151)",c:"europe",v:"Credential phishing, CMS exploitation, hijacked social/news portals",s:"Compromised Eastern European government portals to pair technical intrusions with coordinated disinformation."},
{i:"Telecoms, Semiconductors & Healthcare",g:"APT41 (Brass Typhoon)",c:"asia",v:"Mass web/SQLi scanning, edge appliance exploits, ShadowPad/Winnti rootkits",s:"Conducted dual-use espionage and IP theft across Asian telecoms, chipmakers, and healthcare networks."},
{i:"Defense, Think Tanks & Maritime",g:"Kimsuky, SideWinder, Transparent Tribe",c:"asia",v:"Tailored spear-phishing (T1566), MSHTML/Office exploits, Linux ELF & macOS implants",s:"Exfiltrated foreign policy research, maritime intelligence, and defense personnel data across East and South Asia."},
{i:"Telecoms, Government & Energy",g:"MuddyWater, BackdoorDiplomacy, Earth Lusca",c:"africa",v:"Legitimate RMM abuse (Atera, SimpleHelp), unpatched Exchange/web servers, watering holes",s:"Established persistent espionage footholds inside North and East African ministries of foreign affairs, embassies, and telecom operators."},
{i:"Banking & Central Banks",g:"Lazarus Group (BlueNoroff)",c:"africa",v:"Targeted bank admin spear-phishing, valid account abuse (T1078)",s:"Compromised interbank transfer and SWIFT infrastructure across regional financial institutions for high-value financial theft."},
{i:"Financial Services & Government",g:"Blind Eagle (APT-C-36), Lazarus",c:"south america",v:"Tax/gov spear-phishing, VBScript/PowerShell stagers, macOS RustBucket / AppleJeus",s:"Harvested banking credentials across Colombia/LATAM via AsyncRAT/BitRAT and targeted regional crypto exchanges."},
{i:"Military, Intelligence & Telecoms",g:"Machete (APT-C-43), Salt Typhoon",c:"south america",v:"Python espionage frameworks (T1059.006), edge router & Exchange exploits",s:"Exfiltrated GIS/military files from LATAM defense agencies and penetrated regional telecommunications providers."},
{i:"Defense, Maritime & Higher Education",g:"APT40 (Leviathan)",c:"oceania",v:"Rapid N-day CVE weaponization (hours post-PoC), web shells (T1505.003)",s:"Compromised Australian/Pacific government, maritime, and university networks by exploiting newly disclosed edge appliance flaws."},
{i:"Energy, Utilities & Aerospace",g:"Volt Typhoon, Lazarus Group",c:"oceania",v:"SOHO router pre-positioning, LinkedIn recruiter lures with trojanized code",s:"Targeted Five Eyes critical infrastructure for persistence and defense/aerospace engineers for intellectual property theft."},
{i:"Energy, Oil & Gas, Aviation",g:"APT33 (Peach Sandstorm), APT34 (OilRig)",c:"middle east",v:"Password spraying (T1110.003), Exchange N-days, DNS tunneling, destructive wipers",s:"Compromised regional petrochemical, energy, and aviation networks across the Gulf for long-term espionage and disruptive wiper operations."},
{i:"Telecoms, Government & Travel",g:"MuddyWater, APT39 (Chafer)",c:"middle east",v:"Legitimate RMM abuse (T1219), web shells on public-facing servers (T1505.003)",s:"Exfiltrated subscriber call records, travel/PNR data, and ministerial communications across Middle Eastern telecoms and government agencies."}
];
function renderIndustrySuccess(cont){
  const list=cont==="world"?industryData:industryData.filter(x=>x.c===cont);
  document.getElementById("industry-title").textContent=(cont==="world"?"GLOBAL TARGETED INDUSTRIES & APT SUCCESSES ("+list.length+" PROFILES)":cont.toUpperCase()+" TARGETED INDUSTRIES & APT SUCCESSES ("+list.length+" PROFILES)")+" // OPERATIONAL IMPACT";
  const tb=document.getElementById("industry-tbody"); tb.innerHTML="";
  list.forEach(x=>{
    const tr=document.createElement("tr");
    tr.innerHTML=`<td style="color:#f59e0b;font-weight:600">${x.i}</td><td style="color:#fb7185">${x.g}</td><td style="color:#94a3b8;text-transform:uppercase">${x.c}</td><td style="color:#38bdf8;font-size:.76rem">${x.v}</td><td style="color:#e2e8f0;font-size:.78rem">${x.s}</td>`;
    tb.appendChild(tr);
  });
}

renderMap("all","world");
</script>
