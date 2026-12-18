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

- [[Features Overview]] — Hermes Agent includes a rich set of capabilities that extend far beyond basic chat. From persistent memory and file-aware context to browser automation and voice conversations, these features work together to make Hermes a powerful autonomous assistant.
- [[Tools & Toolsets]] — Overview of Hermes Agent's tools — what's available, how toolsets work, and terminal backends
- [[Skills System]] — On-demand knowledge documents — progressive disclosure, agent-managed skills, and the Skills Hub
- [[Curator]] — Background maintenance for agent-created skills — usage tracking, staleness, archival, and LLM-driven review
- [[Persistent Memory]] — How Hermes Agent remembers across sessions — MEMORY.md, USER.md, and session search
- [[Memory Providers]] — External memory provider plugins — Honcho, OpenViking, Mem0, Hindsight, Holographic, Supermemory, ByteRover, RetainDB
- [[Context Files]] — Project context files — .hermes.md, AGENTS.md, CLAUDE.md, global SOUL.md, and .cursorrules — automatically injected into every conversation
- [[Context References]] — Inline @-syntax for attaching files, folders, git diffs, and URLs directly into your messages
- [[Personality & SOUL.md]] — Customize Hermes Agent's personality with a global SOUL.md, built-in personalities, and custom persona definitions
- [[Plugins]] — Extend Hermes with custom tools, hooks, and integrations via the plugin system
- [[Built-in Plugins]] — Plugins shipped with Hermes Agent that run automatically via lifecycle hooks — disk-cleanup and friends
- [[Agent Screen]] — On a headless Linux machine (a server, a cloud VM, Hermes Cloud) each agent gets its own desktop: an Xfce screen the agent's computer_use and headed browser act on, streamed live into Hermes Desktop. Watch what the agent does, take over when it hits a login, 2FA prompt, CAPTCHA or payment step, then hand control back and let it continue with the session you just signed in to. The agent keeps working after you close the app or turn off your laptop; the screen lives on that machine, not on your laptop. If the gateway runs its terminal in a sandbox (terminal.backend: docker, ssh, or a streaming plugin backend such as singularity), the screen lives inside that sandbox instead, alongside the shell, so the agent's computer_use and browser never act outside the boundary you drew (see Where the screen runs).
- [[Codex App-Server Runtime|Codex App-Server Runtime (optional)]] — Hermes can optionally hand openai/*, openai-codex/* and named custom provider turns to the Codex CLI app-server instead of running its own tool loop. When enabled, terminal commands, file edits, sandboxing, and MCP tool calls all execute inside Codex's runtime — Hermes becomes the shell around it (sessions DB, slash commands, gateway, memory and skill review).
- [[Computer Use]] — Hermes Agent can drive your desktop — clicking, typing, scrolling, dragging — in the background on macOS, Windows, and Linux. Your cursor doesn't move, keyboard focus doesn't change, and your virtual desktops / Spaces don't switch on you. You and the agent co-work on the same machine.
- [[Passwords & Logins]] — The agent signs into sites, pays and fills addresses for you without ever seeing a password.
- [[Deliverable Mode|Deliverable Mode (Artifacts in Chat)]] — How the agent ships generated charts, PDFs, spreadsheets, and other files as native attachments in messaging platforms.
- [[Document Extraction]] — How read_file converts PDFs, Office documents, and notebooks to text — and what to do when a PDF is scanned images
- [[Execution on This Computer]] — Let a remote or Hermes Cloud agent run commands and read and edit files on the computer where the Hermes Desktop app is open.
- [[Extending the Dashboard]] — Deprecated — build themes and plugins for the legacy Hermes web dashboard; new extensions should target the Desktop Plugin SDK
- [[Session Heartbeats (now - loop)|Session Heartbeats]] — /heartbeat retired into /loop: /heartbeat every 10m X is now /loop 10m X --later --forever.
- [[Multi-gateway deployment|Kanban Multi-Gateway Deployment]] — How one dispatcher serves a shared Kanban board and which gateway sends notifications
- [[Kanban worker lanes]] — A worker lane is a class of process that the kanban dispatcher can route tasks to. Each lane has an identity (the assignee string), a spawn mechanism, and a contract for what it must do with the task once spawned.
- [[Language Packs]] — Add or override UI languages for the CLI, gateway, TUI and Desktop with a plugin or a personal overlay
- [[Recurring Loops ( - loop)|Recurring Loops]] — Re-run a prompt on a recurring interval inside your session — Hermes' take on Claude Code's /loop.
- [[Language Server Protocol (LSP)|LSP — Semantic Diagnostics]] — Real language servers (ty, tsrs, gopls, rust-analyzer, …) wired into the post-write lint check used by write_file and patch.
- [[Mixture of Agents]] — Create named MoA presets that appear as selectable models under the Mixture of Agents provider
- [[Pets|Pets (Petdex Mascots)]] — Adopt an animated mascot that reacts to agent activity across the CLI, TUI, and desktop app
- [[Plugin Catalog]] — Give Hermes new powers with reviewed plugins you can install in one click
- [[Skins & Themes]] — Customize the Hermes CLI with built-in and user-defined skins
- [[Spotify]] — Hermes can control Spotify — playback, queue, search, playlists, saved tracks/albums, and listening history — through the official spotify plugin from the plugin catalog. It uses Spotify's Web API with PKCE OAuth. The plugin is maintained by Nous Research in NousResearch/hermes-official-plugins and is not part of Hermes core. Tokens are stored in ~/.hermes/auth.json and refreshed automatically on 401; you only log in once per machine (refresh tokens expire after ~6 months; re-run hermes spotify login when they do).
- [[Subscription Proxy]] — Use your Nous Portal subscription (or other OAuth provider) as an OpenAI-compatible endpoint for external apps
- [[Nous Tool Gateway]] — One subscription, every tool. Web search, image generation, TTS, and cloud browsers — all routed through Nous Portal with no extra API keys.
- [[Tool Search]] — When you have many MCP servers or non-core plugin tools attached to a session, their JSON schemas can consume a substantial fraction of the context window on every turn — even when only a few of them are relevant to what the user actually asked for.
- [[Wake Word (Hey Hermes)|Wake Word]] — Hands-free 'Hey Hermes' wake word — start a voice session by speaking, the 'Hey Siri' way
- [[Hermes Web Dashboard]] — Deprecated browser-based administration panel — replaced by the gateway Webapp (hermes webapp) and Hermes Desktop
- [[Web Search & Extract]] — Search the web and extract page content with multiple backend providers — including free self-hosted SearXNG.
- [[Webapp Authentication]] — Configure remote sign-in for the Hermes gateway Webapp and remote Desktop connections — Nous Portal OAuth, username/password, deployment session tokens, and self-hosted OIDC
- [[X (Twitter) Search]] — Search X (Twitter) posts and threads from within the agent using xAI's built-in x_search Responses tool — works with either a SuperGrok OAuth login or an XAI_API_KEY.
