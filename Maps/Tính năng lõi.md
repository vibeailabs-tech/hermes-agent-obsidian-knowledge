---
title: Tính năng lõi
type: map
tags:
  - hermes
  - map
---

# Tính năng lõi

Tool, skill, memory, context, plugin, và các năng lực gắn vào từng phiên.

Mục trong docs gốc: Core Features.

- [[Features Overview]]
- [[Tools & Toolsets|Tools]] — Overview of Hermes Agent's tools — what's available, how toolsets work, and terminal backends
- [[Skills System]] — On-demand knowledge documents — progressive disclosure, agent-managed skills, and the Skills Hub
- [[Curator]] — Background maintenance for agent-created skills — usage tracking, staleness, archival, and LLM-driven review
- [[Persistent Memory|Memory]] — How Hermes Agent remembers across sessions — MEMORY.md, USER.md, and session search
- [[Memory Providers]] — External memory provider plugins — Honcho, OpenViking, Mem0, Hindsight, Holographic, Supermemory, ByteRover, RetainDB
- [[Context Files]] — Project context files — .hermes.md, AGENTS.md, CLAUDE.md, global SOUL.md, and .cursorrules — automatically injected into every conversation
- [[Context References]] — Inline @-syntax for attaching files, folders, git diffs, and URLs directly into your messages
- [[Personality & SOUL.md]] — Customize Hermes Agent's personality with a global SOUL.md, built-in personalities, and custom persona definitions
- [[Plugins]] — Extend Hermes with custom tools, hooks, and integrations via the plugin system
- [[Built-in Plugins]] — Plugins shipped with Hermes Agent that run automatically via lifecycle hooks — disk-cleanup and friends
- [[Agent Screen]]
- [[Codex App-Server Runtime (optional)]]
- [[Computer Use]]
- [[Passwords & Logins]] — The agent signs into sites, pays and fills addresses for you without ever seeing a password.
- [[Deliverable Mode (Artifacts in Chat)]] — How the agent ships generated charts, PDFs, spreadsheets, and other files as native attachments in messaging platforms.
- [[Document Extraction]] — How read_file converts PDFs, Office documents, and notebooks to text — and what to do when a PDF is scanned images
- [[Execution on This Computer]] — Let a remote or Hermes Cloud agent run commands and read and edit files on the computer where the Hermes Desktop app is open.
- [[Extending the Dashboard]] — Deprecated — build themes and plugins for the legacy Hermes web dashboard; new extensions should target the Desktop Plugin SDK
- [[Session Heartbeats]] — /heartbeat retired into /loop: /heartbeat every 10m X is now /loop 10m X --later --forever.
- [[Kanban Multi-Gateway Deployment]] — Running one kanban board across several per-agent gateways: single dispatcher, agent-owned delivery
- [[Kanban worker lanes]]
- [[Language Packs]] — Add or override UI languages for the CLI, gateway, TUI and Desktop with a plugin or a personal overlay
- [[Recurring Loops]] — Re-run a prompt on a recurring interval inside your session — Hermes' take on Claude Code's /loop.
- [[LSP — Semantic Diagnostics]] — Real language servers (ty, tsrs, gopls, rust-analyzer, …) wired into the post-write lint check used by write_file and patch.
- [[Mixture of Agents]] — Create named MoA presets that appear as selectable models under the Mixture of Agents provider
- [[Pets (Petdex Mascots)]] — Adopt an animated mascot that reacts to agent activity across the CLI, TUI, and desktop app
- [[Plugin Catalog]] — Give Hermes new powers with reviewed plugins you can install in one click
- [[Skins & Themes]] — Customize the Hermes CLI with built-in and user-defined skins
- [[Spotify]]
- [[Subscription Proxy]] — Use your Nous Portal subscription (or other OAuth provider) as an OpenAI-compatible endpoint for external apps
- [[Nous Tool Gateway]] — One subscription, every tool. Web search, image generation, TTS, and cloud browsers — all routed through Nous Portal with no extra API keys.
- [[Tool Search]]
- [[Wake Word]] — Hands-free 'Hey Hermes' wake word — start a voice session by speaking, the 'Hey Siri' way
- [[Hermes Web Dashboard]] — Deprecated browser-based administration panel — replaced by the gateway Webapp (hermes webapp) and Hermes Desktop
- [[Web Search & Extract]] — Search the web and extract page content with multiple backend providers — including free self-hosted SearXNG.
- [[Webapp Authentication]] — Configure remote sign-in for the Hermes gateway Webapp and remote Desktop connections — Nous Portal OAuth, username/password, deployment session tokens, and self-hosted OIDC
- [[X (Twitter) Search]] — Search X (Twitter) posts and threads from within the agent using xAI's built-in x_search Responses tool — works with either a SuperGrok OAuth login or an XAI_API_KEY.
