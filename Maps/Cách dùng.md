---
title: Cách dùng
type: map
tags:
  - hermes
  - map
---

# Cách dùng

CLI, cấu hình, phiên, profile, desktop, bảo mật, và các file điều khiển agent.

Mục trong docs gốc: Using Hermes.

- [[CLI Interface]] — Master the Hermes Agent terminal interface — commands, keybindings, personalities, and more
- [[TUI]] — Launch the modern terminal UI for Hermes — mouse-friendly, rich overlays, and non-blocking input.
- [[Hermes Agent Configuration]] — Configure Hermes Agent — config.yaml, providers, models, API keys, and more
- [[Configuring Models]] — Hermes uses two kinds of model slots:
- [[Sessions]] — Session persistence, resume, search, management, and per-platform session tracking
- [[Agents - Running Multiple Agents|Agents: Running Multiple Agents]] — Run multiple independent Hermes agents on the same machine — each with its own config, API keys, memory, sessions, skills, and gateway state.
- [[Git Worktrees]] — Run multiple Hermes agents safely on the same repository using git worktrees and isolated checkouts
- [[Hermes Docker Setup]] — Running Hermes Agent in Docker and using Docker as a terminal backend
- [[Security]] — Security model, dangerous command approval, user authorization, container isolation, and production deployment best practices
- [[Checkpoints and - rollback|Checkpoints and /rollback]] — Filesystem safety nets for destructive operations using shadow git repos and automatic snapshots
- [[Backup & Transfer]] — Back up your whole agent, or replace a Hermes Cloud agent with it, from Settings
- [[Agents]] — Turn your Hermes agents into a roster of named teammates — each with its own chat, role, model, memory, skills, and avatar. Agents run routines, share group chats, and message each other.
- [[Hermes Desktop]] — The native Hermes desktop app and browser Webapp — chat with streaming tool output, side-by-side previews, a file browser, voice, cron, agents, skills, and settings on macOS, Windows, and Linux.
- [[Egress proxy]] — Optional outbound credential-injection firewall for remote terminal sandboxes. The sandbox only ever holds opaque proxy tokens; real API keys never leave the host.
- [[Egress credential-injection proxy (iron-proxy)]] — When Hermes runs your agent inside a Docker terminal sandbox, that sandbox normally holds your real upstream API keys (OPENROUTER_API_KEY, OPENAI_API_KEY, etc.). A prompt-injected agent in that sandbox can cat ~/.config/openrouter/auth.json or printenv | grep -i key and exfiltrate them.
- [[Network Egress Isolation for Docker Deployments|Network Egress Isolation (Docker)]] — Segment Docker networks so the agent sandbox can only reach allowlisted hosts
- [[Import from Other Agents]] — One-command import of an OpenClaw (~/.openclaw), Claude Code (~/.claude), OpenAI Codex CLI (~/.codex), Cursor (~/.cursor), Grok Bot or OpenBot setup into Hermes — instructions, rules, allowlists, MCP servers, skills, memories and Grok Bot / OpenBot routines.
- [[Local Models]] — Run models entirely on your own machine — no account, no API key, nothing leaves your computer.
- [[Managed Scope]] — Administrator-pinned, user-immutable config and secrets via a system-level managed directory
- [[Hermes Mobile]] — Connect the Hermes Mobile app to your self-hosted Hermes gateway over Tailscale Serve or Cloudflare Tunnel with Nous Portal OAuth and end-to-end encrypted push notifications.
- [[Connecting Desktop to Many Hermes Instances]] — Register every Hermes backend you own — the local runtime, remote machines on your LAN or VPS, SSH hosts, and Hermes Cloud instances — in one desktop app, and use the agents on all of them side by side. Every registered machine is connected all the time: Desktop dials each one when it starts, keeps its connection open, and redials it if it drops, so there is no switching cost and background agents keep streaming whichever machine you are looking at.
- [[Running Many Gateways at Once]] — Operate multiple agents — each with its own bot tokens, sessions, and memory — as managed services on a single machine. This page covers the operational concerns: starting them all together, viewing logs across agents, preventing the host from sleeping, and recovering from common launchd/systemd quirks.
- [[Agent Distributions - Share a Whole Agent|Agent Distributions: Share a Whole Agent]] — An agent distribution packages a complete Hermes agent — personality, skills, cron jobs, MCP connections, config — as a git repository. Anyone with access to the repo can install the whole agent with one command, update it in place, and keep their own memories, sessions, and API keys untouched.
- [[Remote Config]] — Serve each agent's config from the config plane instead of config.yaml
- [[Secrets]] — Hermes can pull API keys from external secret managers at process startup instead of storing them in ~/.hermes/.env. The bootstrap token for the secret manager lives in .env; every other provider key (OpenAI, Anthropic, OpenRouter, etc.) can stay in the manager and rotate centrally.
- [[Bitwarden Secrets Manager]] — Pull API keys from Bitwarden Secrets Manager at process startup instead of storing them in plaintext inside ~/.hermes/.env. One bootstrap secret (a machine-account access token) replaces N per-provider keys, and rotating a credential becomes a single change in the Bitwarden web app.
- [[Command Helper Secret Source]] — Resolve credentials by running your own helper command at startup — any secret store with a CLI works: keepassxc-cli, secret-tool (GNOME Keyring), pass, gpg, Vaultwarden's CLI, or a script that cats a tmpfs env file. The helper prints KEY=VALUE lines on stdout; Hermes applies them through the same orchestrator as Bitwarden and 1Password, so you can enable any combination of sources simultaneously.
- [[1Password]] — Resolve provider API keys from 1Password at process startup instead of storing them in plaintext inside ~/.hermes/.env. You keep your keys as 1Password items and reference them by op://vault/item/field; rotating a credential becomes a single change in 1Password.
- [[Session storage recovery|Session Storage Recovery]] — What to do when Hermes says another process holds an old copy of the session database's write-ahead log, and what the files beside state.db are
- [[Google Workspace Skill|Google Workspace — Gmail, Calendar, Drive, Sheets & Docs]] — Send email, manage calendar events, search Drive, read/write Sheets, and access Docs — all through OAuth2-authenticated Google APIs
- [[Switching to a source install|Switching to a Source Install]] — Run a separate source checkout without overwriting packaged files or losing track of user data
- [[Which File Does What|Which File Does What?]] — SOUL.md vs USER.md vs MEMORY.md vs AGENTS.md — a one-page map of the agent's files, who writes each one, and when the agent actually sees them
- [[Windows (Native) Guide]] — Run Hermes Agent natively on Windows 10 / 11 — install, feature matrix, UTF-8 console, Git Bash, gateway as a Scheduled Task, editor handling, PATH, uninstall, and common pitfalls
- [[Windows (WSL2) Guide]] — Run Hermes Agent on Windows via WSL2 — setup, filesystem access between Windows and Linux, networking, and common pitfalls
