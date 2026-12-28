---
layout: default
title: AI Cybersecurity
permalink: /ai-cybersecurity/
---

<style>
  .ai-hero { background: linear-gradient(135deg, #0d1117 0%, #161b22 100%); border: 1px solid #30363d; border-left: 4px solid #58a6ff; border-radius: 8px; padding: 1.5rem; margin-bottom: 2rem; }
  .ai-hero h1 { margin: 0 0 0.5rem; font-size: 1.9rem; color: #f0f6fc; }
  .ai-hero p { margin: 0; color: #8b949e; line-height: 1.6; }
  .ai-hero a { color: #79c0ff; text-decoration: none; border-bottom: 1px dotted #58a6ff; }
  .ai-hero a:hover { color: #a5d6ff; border-bottom-style: solid; }
  .ai-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 2.5rem; }
  .ai-card { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 1.15rem; }
  .ai-card h3 { margin: 0 0 0.5rem; font-size: 1.05rem; color: #58a6ff; }
  .ai-card p { margin: 0; font-size: 0.9rem; color: #c9d1d9; line-height: 1.5; }
  .ai-tag { display: inline-block; font-size: 0.72rem; font-family: monospace; background: #21262d; color: #79c0ff; padding: 2px 6px; border-radius: 4px; margin-top: 0.65rem; margin-right: 4px; text-decoration: none; }
  a.ai-tag:hover { background: #30363d; color: #a5d6ff; text-decoration: underline; }
  .ai-feed-header { border-bottom: 1px solid #30363d; padding-bottom: 0.5rem; margin-bottom: 1.25rem; display: flex; justify-content: space-between; align-items: baseline; }
  .ai-post-item { border-bottom: 1px solid #21262d; padding: 1rem 0; }
  .ai-post-item a { font-size: 1.15rem; font-weight: 600; color: #58a6ff; text-decoration: none; }
  .ai-post-item a:hover { text-decoration: underline; }
  .ai-post-meta { font-size: 0.85rem; color: #8b949e; margin-top: 0.25rem; }
</style>

<div class="ai-hero">
  <h1>AI Cybersecurity Intelligence</h1>
  <p>Tracking offensive AI tradecraft, agentic system exploitation, model supply-chain vulnerabilities, and autonomous defense architectures—mapped to <strong><a href="https://atlas.mitre.org/" target="_blank" rel="noopener noreferrer">MITRE ATLAS</a></strong> and the <strong><a href="https://genai.owasp.org/" target="_blank" rel="noopener noreferrer">OWASP Top 10 for LLM &amp; Agentic Applications</a></strong>.</p>
</div>

<div class="ai-grid">
  <div class="ai-card">
    <h3>Agentic AI &amp; Tool Abuse</h3>
    <p>Multi-agent hijacking, Model Context Protocol (MCP) server exploitation, memory/context poisoning, and unauthorized autonomous tool execution.</p>
    <a class="ai-tag" href="https://modelcontextprotocol.io/" target="_blank" rel="noopener noreferrer">MCP ↗</a>
    <span class="ai-tag">Agent Hijacking</span>
    <span class="ai-tag">Excessive Agency</span>
  </div>
  <div class="ai-card">
    <h3>LLM &amp; RAG Exploitation</h3>
    <p>Indirect prompt injection via external data sources, vector database poisoning, cross-tenant RAG data leakage, and system prompt extraction.</p>
    <span class="ai-tag">Prompt Injection</span>
    <span class="ai-tag">RAG Poisoning</span>
    <a class="ai-tag" href="https://genai.owasp.org/llmrisk/llm01-prompt-injection/" target="_blank" rel="noopener noreferrer">OWASP LLM01 ↗</a>
  </div>
  <div class="ai-card">
    <h3>Model Supply Chain &amp; Infra</h3>
    <p>Malicious serialized weights (Pickle/Safetensors bypasses), compromised Hugging Face hubs, inference server RCEs (vLLM, Ollama, Ray), and GPU side-channels.</p>
    <a class="ai-tag" href="https://atlas.mitre.org/" target="_blank" rel="noopener noreferrer">MITRE ATLAS ↗</a>
    <span class="ai-tag">Inference RCE</span>
    <span class="ai-tag">Supply Chain</span>
  </div>
  <div class="ai-card">
    <h3>Autonomous Defense &amp; Governance</h3>
    <p>AI-driven SOC triage, runtime LLM guardrails, identity/NHI governance for autonomous agents, and shadow AI data loss prevention (DLP).</p>
    <span class="ai-tag">vSOC</span>
    <span class="ai-tag">NHI Governance</span>
    <span class="ai-tag">AI DLP</span>
  </div>
</div>

<div class="ai-feed-header">
  <h2>Latest AI Cybersecurity Briefings</h2>
</div>

{% assign ai_posts = site.categories['ai-cybersecurity'] %}
{% if ai_posts and ai_posts.size > 0 %}
  {% for post in ai_posts %}
    <div class="ai-post-item">
      <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
      <div class="ai-post-meta">{{ post.date | date: "%B %d, %Y" }}</div>
    </div>
  {% endfor %}
{% else %}
  <p style="color:#8b949e;">No dedicated AI Cybersecurity briefings published yet. Automated coverage will populate here on the next pipeline run.</p>
{% endif %}
