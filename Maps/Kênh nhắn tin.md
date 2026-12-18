---
title: Kênh nhắn tin
type: map
tags:
  - hermes
  - map
---

# Kênh nhắn tin

Một gateway phục vụ nhiều nền tảng. Mỗi note là một kênh.

Mục trong docs gốc: Messaging Platforms.

- [[Messaging Gateway]] — Chat with Hermes from Telegram, Discord, Slack, WhatsApp, Signal, SMS, Email, Home Assistant, Mattermost, Matrix, DingTalk, Yuanbao, Microsoft Teams, LINE, Raft, Webhooks, or any OpenAI-compatible frontend via the API server — architecture and setup overview
- [[Telegram Setup|Telegram]] — Set up Hermes Agent as a Telegram bot
- [[Discord Setup|Discord]] — Set up Hermes Agent as a Discord bot
- [[Slack Setup|Slack]] — Set up Hermes Agent as a Slack bot using Socket Mode
- [[WhatsApp Setup|WhatsApp]] — Set up Hermes Agent as a WhatsApp bot via the built-in Baileys bridge
- [[Signal Setup|Signal]] — Set up Hermes Agent as a Signal messenger bot via signal-cli daemon
- [[Email Setup|Email]] — Set up Hermes Agent as an email assistant via IMAP/SMTP
- [[SMS Setup (Twilio)|SMS (Twilio)]] — Set up Hermes Agent as an SMS chatbot via Twilio
- [[Matrix Setup|Matrix]] — Set up Hermes Agent as a Matrix bot
- [[Mattermost Setup|Mattermost]] — Set up Hermes Agent as a Mattermost bot
- [[Home Assistant Integration|Home Assistant]] — Control your smart home with Hermes Agent via the Home Assistant plugin from the plugin catalog.
- [[Webhooks]] — Receive events from GitHub, GitLab, and other services to trigger Hermes agent runs
- [[A2A (Agent-to-Agent)]] — A2A is the open Agent2Agent protocol (v1.0, stewarded by the Linux Foundation) for communication between independent AI agents. The Hermes A2A plugin works in both directions: your agent can call other A2A agents as tools, and other agents can send tasks to your Hermes over HTTP.
- [[BlueBubbles (iMessage)]] — Connect Hermes to Apple iMessage via BlueBubbles — a free, open-source macOS server that bridges iMessage to any device.
- [[Buzz]] — The Buzz adapter connects Hermes to a Buzz community — Block's open-source human+agent collaboration platform built on the Nostr protocol — and relays messages between Buzz channels (or DMs) and the agent. Outbound traffic shells out to the buzz CLI binary ("JSON in, JSON out"); inbound uses a native Nostr WebSocket subscription (via the already-bundled websockets package) with CLI polling as fallback. No extra Python packages are required — just the buzz binary.
- [[DingTalk]] — DingTalk moved out of Hermes core into the dingtalk Hermes Labs plugin
- [[Feishu - Lark|Feishu / Lark]] — Feishu / Lark moved out of Hermes core into the official feishu plugin
- [[Google Chat Setup|Google Chat]] — Set up Hermes Agent as a Google Chat bot using Cloud Pub/Sub
- [[IRC]] — The IRC adapter connects Hermes to any IRC server and relays messages between an IRC channel (or direct messages) and the agent. It speaks the IRC protocol over Python's stdlib asyncio — no external dependencies, no SDK, no daemon. It works with public networks like Libera.Chat and any self-hosted ircd.
- [[LINE Setup|LINE]] — Set up Hermes Agent as a LINE Messaging API bot
- [[Microsoft Graph Webhook Listener]] — Receive Microsoft Graph change notifications (meetings, calendar, chat, etc.) in Hermes
- [[ntfy]] — ntfy is a simple HTTP-based pub-sub notification service. It works with the free public server at ntfy.sh or any self-hosted instance, and supports any client that can make HTTP requests — phones, browsers, scripts, watches.
- [[Open WebUI Integration|Open WebUI]] — Connect Open WebUI to Hermes Agent via the OpenAI-compatible API server
- [[Photon iMessage]] — Connect Hermes to iMessage through Photon, a managed service that handles the Apple line allocation and abuse-prevention layer so you don't have to run your own Mac relay.
- [[QQ Bot]] — QQ Bot moved out of Hermes core into the official qqbot plugin, installed by default
- [[Raft Setup|Raft]] — Connect Hermes Agent to Raft as an external agent via wake-channel bridge
- [[Hermes Relay (Connector)|Hermes Relay]] — Connect Hermes to messaging platforms through a relay connector that owns the platform credentials — enrollment, capabilities, config, and troubleshooting
- [[SimpleX Chat]] — SimpleX Chat is a private, decentralised messaging platform where users own their contacts and groups. Unlike other platforms, SimpleX assigns no persistent user IDs — every contact is identified by an opaque internal ID generated at connection time, which makes it one of the most private messengers available.
- [[Microsoft Teams Setup|Microsoft Teams]] — Set up Hermes Agent as a Microsoft Teams bot
- [[Microsoft Teams Meetings|Teams Meetings]] — Set up the Microsoft Teams meeting summary pipeline with Microsoft Graph webhooks
- [[WeCom (Enterprise WeChat)]] — WeCom moved out of Hermes core into the wecom Hermes Labs plugin
- [[WeCom Callback (Self-Built App)]] — WeCom callback mode moved out of Hermes core into the wecom Hermes Labs plugin
- [[Weixin (WeChat)]] — Weixin (personal WeChat) moved out of Hermes core into the official weixin plugin, installed by default
- [[WhatsApp Business Cloud API Setup|WhatsApp Business (Cloud API)]] — Set up Hermes Agent as a WhatsApp bot via Meta's official Business Cloud API
- [[Yuanbao]] — Yuanbao moved out of Hermes core into the yuanbao Hermes Labs plugin
