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
- [[Agent Loop Internals]] — Detailed walkthrough of AIAgent execution, API modes, tools, callbacks, and fallback behavior
- [[Prompt Assembly]] — How Hermes builds the system prompt, preserves cache stability, and injects ephemeral layers
- [[Context Compression and Caching]] — Hermes Agent uses a dual compression system and Anthropic prompt caching to manage context window usage efficiently across long conversations.
- [[Gateway Internals]] — How the messaging gateway boots, authorizes users, routes sessions, and delivers messages
- [[Session Storage]] — Hermes Agent uses a SQLite database (~/.hermes/state.db) to persist session metadata, full message history, and model configuration across CLI and gateway sessions. This replaces the earlier per-session JSONL file approach.
- [[Provider Runtime Resolution]] — How Hermes resolves providers, credentials, API modes, and auxiliary models at runtime
- [[Adding Tools]] — How to add a new tool to Hermes Agent — schemas, handlers, registration, and toolsets
- [[Adding Providers]] — How to add a new inference provider to Hermes Agent — auth, runtime resolution, CLI flows, adapters, tests, and docs
- [[Adding a Platform Adapter]] — This guide covers adding a new messaging platform to the Hermes gateway. A platform adapter connects Hermes to an external messaging service (Telegram, Discord, WeCom, etc.) so users can interact with the agent through that service.
- [[Creating Skills]] — How to create skills for Hermes Agent — SKILL.md format, guidelines, and publishing
- [[Extending the CLI]] — Build wrapper CLIs that extend the Hermes TUI with custom widgets, keybindings, and layout changes
- [[ACP Internals]] — How the ACP adapter works: lifecycle, sessions, event bridge, approvals, and tool rendering
- [[Billing lifecycle - client-side state, errors, and recovery|Billing Lifecycle (TUI)]] — Map from every billing/subscription state and typed refusal to the exact TUI copy and recovery action
- [[Building a Browser Provider Plugin|Browser Provider Plugins]] — How to build a cloud browser backend plugin for Hermes Agent
- [[Browser CDP Supervisor]] — How Hermes detects and responds to native JS dialogs and interacts with cross-origin iframes via a persistent CDP connection.
- [[Browser Vault Plugins]] — Add a password manager to browser_vault with ctx.register_login_backend, and the isolation rules it runs under
- [[Chronos managed-cron — agent ↔ NAS wire contract|Chronos Managed-Cron Contract]] — Agent ↔ NAS wire contract for the Chronos cron provider
- [[CLI Internals]] — How hermes_cli is shaped: slash dispatch, config loaders, the skin engine, the transactional update pipeline, and process-identity rules
- [[Codebase Ownership Map]] — Which directories belong to which subsystem, and where the right docs entry point lives for each
- [[Background completion backlogs]] — Interactive surfaces coalesce consecutive background-process completions that are already ready for one conversation into a single notification turn. This does not add a delay or promise to combine jobs that finish at different times. Failures and successful outputs remain in the batch; one completion keeps its original text.
- [[Config Backend Seam]] — Where an agent's user config.yaml is read and written: the ConfigBackend seam, the file and remote backends, and the CI lints that keep every caller on it
- [[Building a Context Engine Plugin|Context Engine Plugins]] — How to build a context engine plugin that replaces the built-in ContextCompressor
- [[Cron Internals]] — How Hermes stores, schedules, edits, pauses, skill-loads, and delivers cron jobs
- [[Delegation Provider Plugins]] — A delegation provider decides how each delegate_task task becomes a child run: which model, provider, endpoint and reasoning effort the subagent uses, or which Hermes agent it runs as. It can also add per-task parameters to the delegate_task schema, such as an enum of agent names or of titled model options, so the model picks a route per task.
- [[Desktop Plugin SDK|Desktop Plugin SDK (@hermes/plugin-sdk)]] — Extend the native Hermes Desktop app — panes, pages, sidebar nav, status bar, palette commands, keybinds, themes, and a scoped backend namespace, with one import and no build step.
- [[Desktop Rig|Desktop Rig: Before/After Screenshots and Live Tests]] — One command that starts headless Desktop legs at any git ref, fake remote machines at any version and a spend-free model, drives scenario scripts over CDP and publishes the shots
- [[Egress proxy internals]] — How the iron-proxy egress firewall integrates with Hermes — module layout, lifecycle, security invariants, and extension points
- [[Classic gateway client (initial migration)|Classic gateway client]] — How hermes chat / --cli attach to the gateway authority
- [[Gateway command parity (local sessions)|Gateway command parity]] — What each local client does with every slash command on the shared gateway
- [[Gateway-owned fresh local sessions|Gateway local sessions]] — Local CLI/TUI sessions as canonical gateway admissions
- [[Gateway Monitoring]] — Health export, structured diagnostics, fleet queries and how to extend the monitoring plane
- [[Session Lifecycle|Gateway Session Lifecycle]] — SessionSource, SessionEntry, SessionStore, session-key rules and multi-user isolation in the gateway
- [[Gateway over SSH - client contract|Gateway over SSH: client contract]] — How an SSH-tunnel client (Desktop or mobile SSH mode) reaches the gateway with hermes gateway attach and hermes gateway tickets
- [[Hosted rooms across local agent owners]] — Hosted room execution uses the canonical session authority. Each agent runs its own ordinary gateway process and owns only its own state database. The source room driver contacts destination owners through their private OS-authenticated control sockets; it never launches a legacy session worker or opens a destination database.
- [[Building an Image Generation Provider Plugin|Image Generation Provider Plugins]] — How to build an image-generation backend plugin for Hermes Agent
- [[macOS bundle updates]] — Tagged macOS bundles use electron-updater. The bundled and Light stamps name that owner. Stable and canary are separate application identities; each updates within its baked channel. Development and bootstrap installs keep checkout updates.
- [[Building a Memory Provider Plugin|Memory Provider Plugins]] — How to build a memory provider plugin for Hermes Agent
- [[Micro-compaction]] — How micro-compaction amortizes context compression cost: triggers, tail sizing, the cached-prefix trade-off
- [[Hermes Middleware|Middleware]] — Behavior-changing plugin middleware for LLM and tool calls: contract, execution order, examples
- [[Building a Model Provider Plugin|Model Provider Plugins]] — How to build a model provider (inference backend) plugin for Hermes Agent
- [[Multiplexing Gateway|Multiplexing Gateway Internals]] — Design of the one-gateway-for-all-agents mode: scope composition, secret scope, inbound routing, persistence
- [[Hermes Observer Hooks|Observer Hooks]] — Read-only telemetry contract for plugins: event families, correlation IDs, payload safety
- [[Plugin LLM Access]] — Run any LLM call from inside a plugin via ctx.llm — chat or structured, sync or async. Host-owned auth, fail-closed trust gate, optional JSON Schema validation.
- [[Build a Hermes Plugin]] — Step-by-step guide to building a complete Hermes plugin with tools, hooks, data files, and skills
- [[Application declarations]] — A plugin whose MCP server fronts a desktop application declares which application that is and what the server needs of it. The core evaluates the declaration on the host and gates the server's tools, and any skill that names the application, on the answer. The parser imports only the standard library and hermes_platform.
- [[Submitting to the Plugin Catalog]] — The full admission guidelines for the Hermes plugin catalog: what to check before you submit, the rules every entry follows, and what reviewers look at
- [[Public plugin API]] — The Hermes modules and names a plugin may import; hermes plugins validate warns on any other Hermes import
- [[PM audit remediation status]] — This is a historical audit record, not a current-head release status page. Counts and native receipts below apply only to the revisions they name. Subsequent work adds shared bundle assembly, signed-package E2E, the stable release gate, Termux APT distribution, and Python 3.14. Those changes do not retroactively extend earlier test receipts.
- [[Programmatic Integration]] — Three protocols for driving hermes-agent from external programs: ACP, the TUI gateway JSON-RPC, and the OpenAI-compatible HTTP API
- [[Relay ↔ Connector Contract (v1, EXPERIMENTAL)|Relay ↔ Connector Contract]] — Wire contract between the Hermes gateway relay adapter and external connectors (experimental)
- [[NeMo Relay Shared Metrics|Relay Shared Metrics]] — NeMo Relay shared metrics: what is exported, consent and retention, staging validation
- [[Building a Secret Source Plugin|Secret Source Plugins]] — How to build a secret-manager backend plugin for Hermes Agent
- [[Shared bundle builds]] — Hermes separates dependency preparation, product builds, and distribution packaging. The compiler and agent-assembly interfaces live in scripts/build/README.md. These are current interfaces, not proof that every distribution passed native acceptance.
- [[Source update completion ownership]] — The command process owns admission, the update lock and output lifetime, pre-update inventory, all-agent snapshots, gateway pause, Git selection/stash/restore and syntax/HEAD guards, and the ZIP download/stage/dirty recheck/release graft/swap. It imports the completion transport before swapping code. Once the final tree is selected (including upstream merge), Git, already-current retry and ZIP all send one versioned JSON request to update_completion.py from that tree. No cached application module is evicted or reloaded in the command process.
- [[Stable release admission and promotion]] — Stable Release is the release gate. A successful builder alone is not a stable release. Stable releases use attempt refs as locks and final tags as publish receipts; neither tag is a workflow trigger. Canary builds have their own scheduled workflow.
- [[State database and FTS recovery|State DB Recovery]] — How Hermes recovers state.db when the FTS index or the file itself is corrupt
- [[Streaming TTS|Streaming TTS Internals]] — Sentence chunker, streaming provider ABC, capability matrix and how to add a streaming TTS provider
- [[Public Subagent Lifecycle API]] — Plugins can launch and supervise fresh Hermes child sessions without importing agent.subagents.spawn, gateway internals, TUI state, or AIAgent fields. The service resolves its parent from the current agent turn, so it works in CLI, gateway, non-interactive, and kanban-worker sessions. Launching outside an active agent turn fails closed with No active Hermes parent session. The facade also works when a plugin runs under plugins.isolation: host.
- [[Terminal Environment Provider Plugins]] — Hermes runs shell commands through a pluggable set of terminal backends. The built-in backends (local, Docker, Modal, Daytona, Vercel Sandbox, SSH) live in the core repo under terminal_backends/. The official Singularity/Apptainer plugin is a complete worked example of this page. Third-party sandbox vendors integrate as plugins instead — a standalone plugin repo installed under ~/.hermes/plugins/, registering a backend the user selects exactly like a built-in one via terminal.backend in config.yaml.
- [[Tools Runtime]] — Runtime behavior of the tool registry, toolsets, dispatch, and terminal environments
- [[Trajectory Format]] — Hermes Agent saves conversation trajectories in ShareGPT-compatible JSONL format for use as training data, debugging artifacts, and reinforcement learning datasets.
- [[Building a Video Generation Provider Plugin|Video Generation Provider Plugins]] — How to build a video-generation backend plugin for Hermes Agent
- [[Building a Web Search Provider Plugin|Web Search Provider Plugins]] — How to build a web-search/extract/crawl backend plugin for Hermes Agent
- [[TUI & Desktop from Worktrees]] — Run the Ink TUI and Electron desktop app from a git worktree without a full pnpm install per checkout
