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

- [[CLI Interface|CLI]] — Master the Hermes Agent terminal interface — commands, keybindings, personalities, and more
- [[TUI|TUI (Ink terminal UI)]] — Launch the modern terminal UI for Hermes — mouse-friendly, rich overlays, and non-blocking input.
- [[Hermes Agent Configuration|Configuration]] — Configure Hermes Agent — config.yaml, providers, models, API keys, and more
- [[Configuring Models]]
- [[Sessions]] — Session persistence, resume, search, management, and per-platform session tracking
- [[Profiles - Running Multiple Agents|Profiles]]
- [[Git Worktrees]] — Run multiple Hermes agents safely on the same repository using git worktrees and isolated checkouts
- [[Hermes Docker Setup|Docker Backend]] — Running Hermes Agent in Docker and using Docker as a terminal backend
- [[Security]] — Security model, dangerous command approval, user authorization, container isolation, and production deployment best practices
- [[Checkpoints and - rollback|Checkpoints & Rollback]] — Filesystem safety nets for destructive operations using shadow git repos and automatic snapshots
- [[Backup & Transfer]] — Back up your whole agent, or replace a Hermes Cloud agent with it, from Settings
- [[Bot Mode]] — Turn your Hermes profiles into a roster of named Bots — each with its own chat, role, model, memory, skills, and avatar. Bots run routines, share group chats, and message each other.
- [[Hermes Desktop]] — The native Hermes desktop app — a polished experience for chatting with Hermes, with streaming tool output, side-by-side previews, a file browser, voice, cron, profiles, skills, and settings. macOS, Windows, and Linux.
- [[Egress proxy]]
- [[Egress credential-injection proxy (iron-proxy)]]
- [[Network Egress Isolation (Docker)]] — Segment Docker networks so the agent sandbox can only reach allowlisted hosts
- [[Import from Other Agents]] — One-command import of an OpenClaw (~/.openclaw), Claude Code (~/.claude), OpenAI Codex CLI (~/.codex), Cursor (~/.cursor), Grok Bot or OpenBot setup into Hermes — instructions, rules, allowlists, MCP servers, skills, memories and Grok Bot / OpenBot routines.
- [[Local Models]] — Run models entirely on your own machine — no account, no API key, nothing leaves your computer.
- [[Managed Scope]] — Administrator-pinned, user-immutable config and secrets via a system-level managed directory
- [[Connecting Desktop to Many Hermes Instances]]
- [[Running Many Gateways at Once]]
- [[Profile Distributions - Share a Whole Agent|Profile Distributions: Share a Whole Agent]]
- [[Remote Config]] — Serve each profile's config from the config plane instead of config.yaml
- [[Secrets]]
- [[Bitwarden Secrets Manager]]
- [[Command Helper Secret Source]]
- [[1Password]]
- [[Session Storage Recovery]] — What to do when Hermes says another process holds an old copy of the session database's write-ahead log, and what the files beside state.db are
- [[Google Workspace — Gmail, Calendar, Drive, Sheets & Docs]] — Send email, manage calendar events, search Drive, read/write Sheets, and access Docs — all through OAuth2-authenticated Google APIs
- [[Switching to a Source Install]] — Run a separate source checkout without overwriting packaged files or losing track of user data
- [[Which File Does What|Which File Does What?]] — SOUL.md vs USER.md vs MEMORY.md vs AGENTS.md — a one-page map of the agent's files, who writes each one, and when the agent actually sees them
- [[Windows (Native) Guide]] — Run Hermes Agent natively on Windows 10 / 11 — install, feature matrix, UTF-8 console, Git Bash, gateway as a Scheduled Task, editor handling, PATH, uninstall, and common pitfalls
- [[Windows (WSL2) Guide]] — Run Hermes Agent on Windows via WSL2 — setup, filesystem access between Windows and Linux, networking, and common pitfalls
