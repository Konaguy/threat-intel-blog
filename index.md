---
layout: default
---

<style>
.threat-radar-hero {
  background: url('{{ "/assets/images/banner-kev.jpg" | relative_url }}') center/cover no-repeat;
  border-bottom: 2px solid #e11d48;
  box-shadow: 0 4px 24px rgba(225, 29, 72, 0.25);
  margin-bottom: 2rem;
  border-radius: 6px;
  overflow: hidden;
}
.threat-radar-overlay {
  background: linear-gradient(135deg, rgba(10, 12, 16, 0.80) 0%, rgba(10, 12, 16, 0.55) 100%),
              repeating-linear-gradient(0deg, rgba(0, 0, 0, 0.14) 0px, rgba(0, 0, 0, 0.14) 1px, transparent 1px, transparent 3px);
  padding: 4rem 2rem;
  text-align: center;
  color: #f8fafc;
}
.threat-radar-overlay h1 {
  font-family: 'JetBrains Mono', 'Fira Code', monospace;
  font-size: 2.75rem;
  letter-spacing: 0.12em;
  margin: 0.75rem 0 0.5rem;
  color: #ffffff;
}
.threat-radar-overlay h1 span { color: #e11d48; }
.threat-radar-overlay p {
  max-width: 650px;
  margin: 0 auto;
  color: #cbd5e1;
  font-size: 1rem;
}
.live-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-family: monospace;
  font-size: 0.78rem;
  letter-spacing: 0.15em;
  color: #fca5a5;
  background: rgba(15, 10, 12, 0.85);
  border: 1px solid rgba(225, 29, 72, 0.55);
  padding: 4px 12px;
  border-radius: 3px;
}
.pulse-dot {
  width: 8px;
  height: 8px;
  background: #e11d48;
  border-radius: 50%;
  box-shadow: 0 0 8px #e11d48;
  animation: pulse 1.5s infinite;
}
@keyframes pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.35; transform: scale(1.25); }
}
</style>

<section class="threat-radar-hero">
  <div class="threat-radar-overlay">
    <span class="live-badge"><span class="pulse-dot"></span> LIVE CISA KEV &amp; THREAT FEED</span>
    <h1>THREAT<span>BRIEF</span></h1>
    <p>Daily Top 20 CISA KEV tracking, active exploitation intelligence, and AI cybersecurity briefings.</p>
  </div>
</section>

{% assign latest_post = site.posts.first %}

<div class="dr-layout">
  <div class="dr-main">
    {% if latest_post %}
    <section class="dr-hero">
      <span class="dr-tag">FEATURED BRIEFING</span>
      <h1 class="dr-hero-title">
        <a href="{{ latest_post.url | relative_url }}">{{ latest_post.title }}</a>
      </h1>
      <div class="dr-meta">{{ latest_post.date | date: "%B %d, %Y" }}</div>
      <p class="dr-excerpt">{{ latest_post.excerpt | strip_html | truncatewords: 40 }}</p>
      <a href="{{ latest_post.url | relative_url }}" class="dr-read-more">Read Full Briefing &rarr;</a>
    </section>
    {% endif %}

    <h2 id="archive" class="dr-section-heading">Recent Threat Briefings</h2>
    <div class="dr-grid">
      {% for post in site.posts offset:1 %}
      <article class="dr-card">
        <span class="dr-tag">{{ post.categories | first | default: "CISA KEV" | upcase }}</span>
        <h3 class="dr-card-title">
          <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
        </h3>
        <div class="dr-meta">{{ post.date | date: "%b %d, %Y" }}</div>
        <p class="dr-excerpt">{{ post.excerpt | strip_html | truncatewords: 24 }}</p>
      </article>
      {% endfor %}
    </div>
  </div>

  <aside class="dr-sidebar">
    <div class="dr-sidebar-box">
      <h3 class="dr-sidebar-title">Latest Briefings</h3>
      <ul class="dr-sidebar-list">
        {% for post in site.posts limit:8 %}
        <li>
          <span class="dr-sidebar-date">{{ post.date | date: "%b %d" }}</span>
          <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
        </li>
        {% endfor %}
      </ul>
    </div>
  </aside>
</div>

<style>
.rb-wrap{margin:2rem 0 2.5rem;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
.rb-head{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #1e293b;padding-bottom:.65rem;margin-bottom:1.15rem}
.rb-title{margin:0;font-family:'JetBrains Mono',monospace;font-size:1.1rem;letter-spacing:.08em;color:#f8fafc;text-transform:uppercase}
.rb-title span{color:#e11d48}
.rb-count{font-family:'JetBrains Mono',monospace;font-size:.75rem;color:#38bdf8}
.rb-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:1rem}
.rb-card{background:#0f141e;border:1px solid #1e293b;border-top:2px solid #334155;border-radius:6px;padding:1.15rem;display:flex;flex-direction:column;justify-content:space-between;transition:border-color .15s,transform .15s}
.rb-card:hover{border-top-color:#e11d48;transform:translateY(-2px)}
.rb-meta{font-family:'JetBrains Mono',monospace;font-size:.72rem;color:#94a3b8;margin-bottom:.45rem}
.rb-card h3{margin:0 0 .55rem;font-size:1.02rem;line-height:1.35}
.rb-card h3 a{color:#f8fafc;text-decoration:none}
.rb-card h3 a:hover{color:#e11d48}
.rb-cats{display:flex;flex-wrap:wrap;gap:.35rem;margin-bottom:.65rem}
.rb-cat{font-family:'JetBrains Mono',monospace;font-size:.66rem;padding:.12rem .42rem;border-radius:3px;text-transform:uppercase;background:rgba(225,29,72,.14);color:#fca5a5;border:1px solid rgba(225,29,72,.35)}
.rb-excerpt{font-size:.84rem;color:#cbd5e1;line-height:1.5;margin:0 0 .9rem}
.rb-read{font-family:'JetBrains Mono',monospace;font-size:.75rem;color:#38bdf8;text-decoration:none;border-bottom:1px dotted #38bdf8;align-self:flex-start}
.rb-read:hover{color:#fff}
</style>

<section id="recent-briefings-grid" class="rb-wrap">
<div class="rb-head">
<h2 class="rb-title">// RECENT <span>INTELLIGENCE BRIEFINGS</span></h2>
<span class="rb-count">LATEST ARCHIVE</span>
</div>
<div class="rb-grid">
{% for post in site.posts offset:1 limit:12 %}
<article class="rb-card">
<div>
<div class="rb-meta">{{ post.date | date: "%B %d, %Y" }}</div>
<h3><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h3>
<div class="rb-cats">
{% for cat in post.categories %}<span class="rb-cat">{{ cat }}</span>{% endfor %}
</div>
<p class="rb-excerpt">{{ post.excerpt | strip_html | normalize_whitespace | truncate: 170 }}</p>
</div>
<a class="rb-read" href="{{ post.url | relative_url }}">READ FULL BRIEFING ↗</a>
</article>
{% endfor %}
</div>
</section>
