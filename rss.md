---
layout: default
title: RSS Feed
permalink: /rss/
---

<h1>RSS Feed</h1>
<p>Copy the feed URL below into your favorite RSS reader (Feedly, NetNewsWire, Inoreader, or Slack) to get daily threat intelligence briefings automatically:</p>

<div style="display:flex; gap:8px; margin:16px 0 24px;">
  <input id="rss-url" type="text" readonly value="{{ '/feed.xml' | absolute_url }}" style="flex:1; padding:10px; font-family:monospace; border:1px solid #444; border-radius:4px; background:#161b22; color:#e6edf3;">
  <button onclick="navigator.clipboard.writeText(document.getElementById('rss-url').value); this.textContent='Copied!';" style="padding:10px 16px; cursor:pointer; border:none; border-radius:4px; background:#238636; color:#fff; font-weight:600;">Copy URL</button>
</div>

<p><a href="{{ '/feed.xml' | relative_url }}">View raw XML feed →</a></p>

<h2>Recent Briefings</h2>
<ul>
  {% for post in site.posts limit:15 %}
    <li>
      <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
      <small>({{ post.date | date: "%b %d, %Y" }})</small>
    </li>
  {% endfor %}
</ul>
