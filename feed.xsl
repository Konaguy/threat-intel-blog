<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="3.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:dc="http://purl.org/dc/elements/1.1/">
  <xsl:output method="html" version="1.0" encoding="UTF-8" indent="yes"/>
  <xsl:template match="/">
    <html lang="en">
      <head>
        <meta charset="UTF-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
        <title><xsl:value-of select="/rss/channel/title"/> — RSS Threat Feed</title>
        <style>
          body{background:#090b10;color:#e2e8f0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;margin:0;padding:2rem 1rem;line-height:1.6}
          .wrap{max-width:920px;margin:0 auto}
          .hero{background:#0f141e;border:1px solid #1e293b;border-top:3px solid #e11d48;border-radius:8px;padding:1.5rem;margin-bottom:1.5rem}
          .hero h1{margin:0 0 .35rem;font-family:monospace;font-size:1.5rem;letter-spacing:.08em;color:#f8fafc}
          .hero h1 span{color:#e11d48}
          .hero p{margin:.25rem 0 .9rem;color:#94a3b8;font-size:.9rem}
          .feed-box{background:#090b10;border:1px solid #334155;border-radius:5px;padding:.65rem .9rem;font-family:monospace;font-size:.82rem;color:#38bdf8;word-break:break-all}
          .nav-back{display:inline-block;margin-top:.85rem;color:#fca5a5;text-decoration:none;font-family:monospace;font-size:.8rem}
          .card{background:#0f141e;border:1px solid #1e293b;border-left:3px solid #38bdf8;border-radius:6px;padding:1.25rem;margin-bottom:1rem}
          .card h2{margin:0 0 .4rem;font-size:1.1rem}
          .card h2 a{color:#f8fafc;text-decoration:none}
          .card h2 a:hover{color:#e11d48}
          .meta{font-family:monospace;font-size:.75rem;color:#94a3b8;margin-bottom:.65rem}
          .cat{display:inline-block;background:rgba(225,29,72,.15);color:#fca5a5;border:1px solid rgba(225,29,72,.4);border-radius:3px;padding:.1rem .45rem;margin-right:.35rem;font-size:.7rem;text-transform:uppercase}
          .desc{color:#cbd5e1;font-size:.88rem;margin:.5rem 0 .8rem}
          .read-btn{font-family:monospace;font-size:.78rem;color:#38bdf8;text-decoration:none;border-bottom:1px dotted #38bdf8}
        </style>
      </head>
      <body>
        <div class="wrap">
          <div class="hero">
            <h1><xsl:value-of select="/rss/channel/title"/> // <span>RSS INTEL FEED</span></h1>
            <p><xsl:value-of select="/rss/channel/description"/></p>
            <div class="feed-box">SUBSCRIBE URL: <xsl:value-of select="/rss/channel/link"/>feed.xml</div>
            <a class="nav-back"><xsl:attribute name="href"><xsl:value-of select="/rss/channel/link"/></xsl:attribute>← Return to THREATBRIEF</a>
          </div>
          <xsl:for-each select="/rss/channel/item">
            <div class="card">
              <h2><a><xsl:attribute name="href"><xsl:value-of select="link"/></xsl:attribute><xsl:value-of select="title"/></a></h2>
              <div class="meta">
                <span><xsl:value-of select="pubDate"/></span>
                <xsl:if test="dc:creator"> · <span><xsl:value-of select="dc:creator"/></span></xsl:if>
              </div>
              <div style="margin-bottom:.5rem">
                <xsl:for-each select="category"><span class="cat"><xsl:value-of select="."/></span></xsl:for-each>
              </div>
              <p class="desc"><xsl:value-of select="description"/></p>
              <a class="read-btn"><xsl:attribute name="href"><xsl:value-of select="link"/></xsl:attribute>OPEN FULL BRIEFING &amp; KEV TABLE ↗</a>
            </div>
          </xsl:for-each>
        </div>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
