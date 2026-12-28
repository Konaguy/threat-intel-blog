<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" version="1.0" encoding="UTF-8" indent="yes"/>
  <xsl:template match="/">
    <html lang="en">
      <head>
        <meta charset="UTF-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
        <title><xsl:value-of select="/rss/channel/title"/> — RSS Feed</title>
        <style>
          body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0d1117; color: #e6edf3; max-width: 820px; margin: 0 auto; padding: 2rem 1.25rem; line-height: 1.6; }
          .banner { background: #161b22; border: 1px solid #30363d; border-left: 4px solid #f78166; padding: 1rem 1.25rem; border-radius: 6px; margin-bottom: 2rem; }
          .banner strong { color: #f78166; }
          h1 { margin: 0 0 0.25rem; font-size: 1.75rem; }
          .subtitle { color: #8b949e; margin: 0 0 1.5rem; }
          .item { border-bottom: 1px solid #21262d; padding: 1.25rem 0; }
          .item a { color: #58a6ff; text-decoration: none; font-size: 1.15rem; font-weight: 600; }
          .item a:hover { text-decoration: underline; }
          .date { color: #8b949e; font-size: 0.85rem; margin-top: 0.25rem; }
          .back { display: inline-block; margin-bottom: 1.5rem; color: #58a6ff; text-decoration: none; font-size: 0.9rem; }
        </style>
      </head>
      <body>
        <a class="back" href="{/rss/channel/link}">← Back to <xsl:value-of select="/rss/channel/title"/></a>
        <div class="banner">
          <strong>RSS Feed:</strong> Copy this page's URL into any RSS reader (Feedly, NetNewsWire, Inoreader, or Slack) to subscribe to daily briefings.
        </div>
        <h1><xsl:value-of select="/rss/channel/title"/></h1>
        <p class="subtitle"><xsl:value-of select="/rss/channel/description"/></p>
        <xsl:for-each select="/rss/channel/item">
          <div class="item">
            <a href="{link}"><xsl:value-of select="title"/></a>
            <div class="date"><xsl:value-of select="pubDate"/></div>
          </div>
        </xsl:for-each>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
