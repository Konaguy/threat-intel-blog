---
layout: default
---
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
