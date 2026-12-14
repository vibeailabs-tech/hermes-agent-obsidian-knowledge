---
title: Developer
type: map
tags:
  - hermes
  - map
---

# Developer

Vòng lặp agent, gateway, plugin, và cách thêm tool hoặc provider.

Mục trong docs gốc: Developer Guide.

- [[Contributing]] — How to contribute to Hermes Agent — dev setup, code style, PR process
- [[Architecture]] — Hermes Agent internals — major subsystems, execution paths, data flow, and where to read next
- [[Agent Loop Internals|Agent Loop]] — Detailed walkthrough of AIAgent execution, API modes, tools, callbacks, and fallback behavior
- [[Prompt Assembly]] — How Hermes builds the system prompt, preserves cache stability, and injects ephemeral layers
- [[Context Compression and Caching|Context Compression & Caching]]
- [[Gateway Internals]] — How the messaging gateway boots, authorizes users, routes sessions, and delivers messages
- [[Session Storage]]
- [[Provider Runtime Resolution|Provider Runtime]] — How Hermes resolves providers, credentials, API modes, and auxiliary models at runtime
- [[Adding Tools]] — How to add a new tool to Hermes Agent — schemas, handlers, registration, and toolsets
- [[Adding Providers]] — How to add a new inference provider to Hermes Agent — auth, runtime resolution, CLI flows, adapters, tests, and docs
- [[Adding a Platform Adapter|Adding Platform Adapters]]
- [[Creating Skills]] — How to create skills for Hermes Agent — SKILL.md format, guidelines, and publishing
- [[Extending the CLI]] — Build wrapper CLIs that extend the Hermes TUI with custom widgets, keybindings, and layout changes
- [[ACP Internals]] — How the ACP adapter works: lifecycle, sessions, event bridge, approvals, and tool rendering
- [[Billing lifecycle - client-side state, errors, and recovery]] — Map from every billing/subscription state and typed refusal to the exact TUI copy and recovery action
- [[Building a Browser Provider Plugin]] — How to build a cloud browser backend plugin for Hermes Agent
- [[Browser CDP Supervisor]] — How Hermes detects and responds to native JS dialogs and interacts with cross-origin iframes via a persistent CDP connection.
- [[Browser Vault Plugins]] — Add a password manager to browser_vault with ctx.register_login_backend, and the isolation rules it runs under
- [[Chronos managed-cron — agent ↔ NAS wire contract]] — Agent ↔ NAS wire contract for the Chronos cron provider
- [[CLI Internals]] — How hermes_cli is shaped: slash dispatch, config loaders, the skin engine, the transactional update pipeline, and process-identity rules
- [[Codebase Ownership Map]] — Which directories belong to which subsystem, and where the right docs entry point lives for each
- [[Background completion backlogs]]
- [[Config Backend Seam]] — Where an agent's user config.yaml is read and written: the ConfigBackend seam, the file and remote backends, and the CI lints that keep every caller on it
- [[Building a Context Engine Plugin]] — How to build a context engine plugin that replaces the built-in ContextCompressor
- [[Cron Internals]] — How Hermes stores, schedules, edits, pauses, skill-loads, and delivers cron jobs
- [[Delegation Provider Plugins]]
- [[Desktop Plugin SDK|Desktop Plugin SDK (@hermes/plugin-sdk)]] — Extend the native Hermes Desktop app — panes, pages, sidebar nav, status bar, palette commands, keybinds, themes, and a scoped backend namespace, with one import and no build step.
- [[Desktop Rig]] — One command that starts headless Desktop legs at any git ref, fake remote machines at any version and a spend-free model, drives scenario scripts over CDP and publishes the shots
- [[Egress proxy internals]] — How the iron-proxy egress firewall integrates with Hermes — module layout, lifecycle, security invariants, and extension points
- [[Classic gateway client (initial migration)]] — How hermes chat / --cli attach to the gateway authority
- [[Gateway command parity (local sessions)]] — What each local client does with every slash command on the shared gateway
- [[Gateway-owned fresh local sessions]] — Local CLI/TUI sessions as canonical gateway admissions
- [[Gateway Monitoring]] — Health export, structured diagnostics, fleet queries and how to extend the monitoring plane
- [[Session Lifecycle]] — SessionSource, SessionEntry, SessionStore, session-key rules and multi-user isolation in the gateway
- [[Gateway over SSH - client contract|Gateway over SSH: client contract]] — How an SSH-tunnel client (Desktop or mobile SSH mode) reaches the gateway with hermes gateway attach and hermes gateway tickets
- [[Hosted rooms across local agent owners]]
- [[Building an Image Generation Provider Plugin]] — How to build an image-generation backend plugin for Hermes Agent
- [[macOS bundle updates]]
- [[Building a Memory Provider Plugin]] — How to build a memory provider plugin for Hermes Agent
- [[Micro-compaction]] — How micro-compaction amortizes context compression cost: triggers, tail sizing, the cached-prefix trade-off
- [[Hermes Middleware]] — Behavior-changing plugin middleware for LLM and tool calls: contract, execution order, examples
- [[Building a Model Provider Plugin]] — How to build a model provider (inference backend) plugin for Hermes Agent
- [[Multiplexing Gateway]] — Design of the one-gateway-for-all-agents mode: scope composition, secret scope, inbound routing, persistence
- [[Hermes Observer Hooks]] — Read-only telemetry contract for plugins: event families, correlation IDs, payload safety
- [[Plugin LLM Access]] — Run any LLM call from inside a plugin via ctx.llm — chat or structured, sync or async. Host-owned auth, fail-closed trust gate, optional JSON Schema validation.
- [[Build a Hermes Plugin]] — Step-by-step guide to building a complete Hermes plugin with tools, hooks, data files, and skills
- [[Application declarations]]
- [[Submitting to the Plugin Catalog]] — The full admission guidelines for the Hermes plugin catalog: what to check before you submit, the rules every entry follows, and what reviewers look at
- [[Public plugin API]] — The Hermes modules and names a plugin may import; hermes plugins validate warns on any other Hermes import
- [[PM audit remediation status]]
- [[Programmatic Integration]] — Three protocols for driving hermes-agent from external programs: ACP, the TUI gateway JSON-RPC, and the OpenAI-compatible HTTP API
- [[Relay ↔ Connector Contract (v1, EXPERIMENTAL)]] — Wire contract between the Hermes gateway relay adapter and external connectors (experimental)
- [[NeMo Relay Shared Metrics]] — NeMo Relay shared metrics: what is exported, consent and retention, staging validation
- [[Building a Secret Source Plugin]] — How to build a secret-manager backend plugin for Hermes Agent
- [[Shared bundle builds]]
- [[Source update completion ownership]]
- [[Stable release admission and promotion]]
- [[State database and FTS recovery]] — How Hermes recovers state.db when the FTS index or the file itself is corrupt
- [[Streaming TTS]] — Sentence chunker, streaming provider ABC, capability matrix and how to add a streaming TTS provider
- [[Public Subagent Lifecycle API]]
- [[Terminal Environment Provider Plugins]]
- [[Tools Runtime]] — Runtime behavior of the tool registry, toolsets, dispatch, and terminal environments
- [[Trajectory Format]]
- [[Building a Video Generation Provider Plugin]] — How to build a video-generation backend plugin for Hermes Agent
- [[Building a Web Search Provider Plugin]] — How to build a web-search/extract/crawl backend plugin for Hermes Agent
- [[TUI & Desktop from Worktrees]] — Run the Ink TUI and Electron desktop app from a git worktree without a full pnpm install per checkout
