---
title: Tích hợp
type: map
tags:
  - hermes
  - map
---

# Tích hợp

Provider, MCP, API server, Nous Portal, và bộ nhớ ngoài.

Mục trong docs gốc: Integrations.

- [[Integrations]] — Hermes Agent connects to external systems for AI inference, tool servers, IDE workflows, programmatic access, and more. These integrations extend what Hermes can do and where it can run.
- [[LLM and Model Providers]] — This page covers setting up inference providers for Hermes Agent — from cloud APIs like OpenRouter and Anthropic, to self-hosted endpoints like Ollama and vLLM, to advanced routing and fallback configurations. You need at least one provider configured to use Hermes.
- [[MCP (Model Context Protocol)]] — Connect Hermes Agent to external tool servers via MCP — and control exactly which MCP tools Hermes loads
- [[ACP Host Integration]] — Use Hermes Agent inside ACP-compatible editors and collaboration platforms
- [[API Server]] — Expose hermes-agent as an OpenAI-compatible API for any frontend
- [[Honcho Memory]] — AI-native persistent memory via Honcho — dialectic reasoning, multi-agent user modeling, and deep personalization
- [[Provider Routing]] — Configure OpenRouter provider preferences to optimize for cost, speed, or quality.
- [[Fallback Providers]] — Configure automatic failover to backup LLM providers when your primary model is unavailable.
- [[Credential Pools]] — Pool multiple API keys or OAuth tokens per provider for automatic rotation and rate limit recovery.
- [[Buzz Integration]] — All three ways to connect Hermes Agent to Buzz — Block's Nostr-based human+agent workspace
- [[NeMo Relay]] — Record Hermes model and tool calls, export traces, and configure NeMo Relay plugins
- [[Nous Portal]] — One subscription, 300+ frontier models, and the Tool Gateway — the recommended way to run Hermes Agent
