---
title: Hướng dẫn
type: map
tags:
  - hermes
  - map
---

# Hướng dẫn

Lối đi có thứ tự: briefing, cron, skill, review PR, model chạy máy mình.

Mục trong docs gốc: Guides & Tutorials.

- [[Tips & Best Practices]] — Practical advice to get the most out of Hermes Agent — prompt tips, CLI shortcuts, context files, memory, cost optimization, and security
- [[Run Local LLMs on Mac|Local LLMs on Mac]] — Set up a local OpenAI-compatible LLM server on macOS with llama.cpp or MLX, including model selection, memory optimization, and real benchmarks on Apple Silicon
- [[Tutorial - Build a Daily Briefing Bot|Daily Briefing Bot]] — Build an automated daily briefing bot that researches topics, summarizes findings, and delivers them to Telegram or Discord every morning
- [[Set Up a Team Telegram Assistant|Team Telegram Assistant]] — Step-by-step guide to setting up a Telegram bot that your whole team can use for code help, research, system admin, and more
- [[Using Hermes as a Python Library|Use Hermes as a Python Library]] — Embed AIAgent in your own Python scripts, web apps, or automation pipelines — no CLI required
- [[Use MCP with Hermes]] — A practical guide to connecting MCP servers to Hermes Agent, filtering their tools, and using them safely in real workflows
- [[Use Voice Mode with Hermes]] — A practical guide to setting up and using Hermes voice mode across CLI, Telegram, Discord, and Discord voice channels
- [[Use SOUL.md with Hermes]] — How to use SOUL.md to shape Hermes Agent's default voice, what belongs there, and how it differs from AGENTS.md and /personality
- [[Automate Anything with Cron|Automate with Cron]] — Real-world automation patterns using Hermes cron — monitoring, reports, pipelines, and multi-skill workflows
- [[Working with Skills|Work with Skills]] — Find, install, use, and create skills — on-demand knowledge that teaches Hermes new workflows
- [[Delegation & Parallel Work|Delegation Patterns]] — When and how to use subagent delegation — patterns for parallel research, code review, and multi-file work
- [[Tutorial - Build a GitHub PR Review Agent|GitHub PR Review Agent]] — Build an automated AI code reviewer that monitors your repos, reviews pull requests, and delivers feedback — hands-free
- [[Give Your Agent Its Own Email Address]] — Set up a dedicated mailbox your agent can read and send from using the bundled Himalaya skill, with a cron polling pattern and safety notes
- [[Automation Blueprints]] — Ready-to-use automation blueprints — scheduled tasks, GitHub event triggers, API webhooks, and multi-skill workflows
- [[AWS Bedrock]] — Use Hermes Agent with Amazon Bedrock — native Converse API, Anthropic SDK routing, OpenAI models via Bedrock Mantle, IAM authentication, Guardrails, and cross-region inference
- [[Microsoft Foundry]] — Use Hermes Agent with Microsoft Foundry — OpenAI-style and Anthropic-style endpoints, auto-detection of transport and deployed models
- [[Script-Only Cron Jobs]] — Classic watchdog cron jobs that skip the LLM entirely — a script runs on schedule and its stdout gets delivered to your messaging platform. Memory alerts, disk alerts, CI pings, periodic health checks.
- [[Cron Troubleshooting]] — Diagnose and fix common Hermes cron issues — jobs not firing, delivery failures, skill loading errors, and performance problems
- [[Desktop Native Sign-In (RFC 8252)]] — How the Hermes Desktop app signs in to a gated machine using your system browser and PKCE, and how Hermes Cloud accounts and machines are signed in
- [[Hermes Agent with Gemini]] — Run Gemini models from Google in Hermes Agent using your Google AI Ultra plan or a Gemini API key — setup, models, thinking levels, monthly allowance, remote SSH sign-in, and data terms
- [[Google Vertex AI]] — Use Hermes Agent with Gemini on Google Cloud Vertex AI — OAuth2 service account or ADC, GCP billing and quotas, no static API key
- [[Run Hermes Locally with Ollama — Zero API Cost]] — Step-by-step guide to running Hermes Agent entirely on your own machine with Ollama and open-weight models like Gemma 4, no cloud API keys or paid subscriptions needed
- [[Manage Hermes Cloud with MCP]] — Connect Hermes Agent to the Nous Portal MCP server so your local agent can list, start, stop, and manage your Hermes Cloud instances conversationally
- [[Register a Microsoft Graph Application]] — Azure portal walkthrough for creating the app registration that powers the Teams meeting pipeline
- [[Migrate from OpenClaw]] — Complete guide to migrating your OpenClaw / Clawdbot setup to Hermes Agent — what gets migrated, how config maps, and what to check after.
- [[MiniMax OAuth]] — Log into MiniMax via browser OAuth and use MiniMax-M2.7 models in Hermes Agent — no API key required
- [[OAuth over SSH - Remote Hosts|OAuth over SSH / Remote Hosts]] — How to complete browser-based OAuth (Spotify, MCP servers) when Hermes runs on a remote machine, container, or behind a jump box
- [[Operate the Teams Meeting Pipeline]] — Runbook, go-live checklist, and operator worksheet for the Microsoft Teams meeting pipeline
- [[Pipe Script Output to Messaging Platforms]] — Send text from any shell script, cron job, CI hook, or monitoring daemon to Telegram, Discord, Slack, Signal, and other platforms using `hermes send`.
- [[Run Hermes Agent with Nous Portal]] — Start-to-finish walkthrough: subscribe, set up, switch models, enable gateway tools, and verify routing
- [[Run Nemotron 3 Ultra free in Hermes Agent]] — Try NVIDIA Nemotron 3 Ultra on Nous Portal — free June 4–18 — with day 0 support in Hermes Agent
- [[Running Hermes on a Personal or Work Machine]] — A security-posture walkthrough for running Hermes Agent on the machine you live on — what the defaults protect, how to tighten further, and how to undo mistakes
- [[Troubleshooting - My Agent Feels Dumber|Troubleshooting: "My Agent Feels Dumber"]] — A diagnostic checklist for when Hermes seems less capable than before or forgets things mid-session — model switches, context pressure, wrong context detection, and the frozen memory snapshot
- [[Automated GitHub PR Comments with Webhooks]] — Connect Hermes to GitHub so it automatically fetches PR diffs, reviews code changes, and posts comments — triggered by webhooks with no manual prompting
- [[xAI Grok OAuth (SuperGrok - X Premium+)|xAI Grok OAuth (SuperGrok / X Premium+)]] — Sign in with your SuperGrok or X Premium+ subscription to use Grok models in Hermes Agent — no API key required
