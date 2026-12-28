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
