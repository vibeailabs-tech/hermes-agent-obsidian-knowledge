---
title: "Learning Path"
type: source
tags:
  - hermes
  - source
  - getting-started
source: "https://hermes-agent.nousresearch.com/docs/getting-started/learning-path"
description: "Choose your learning path through the Hermes Agent documentation based on your experience level and goals."
---

# Learning Path

Hermes Agent can do a lot — CLI assistant, Telegram/Discord bot, task automation, RL training, and more. This page helps you figure out where to start and what to read based on your experience level and what you're trying to accomplish.

> [!tip] Start Here
> If you haven't installed Hermes Agent yet, begin with the [[Installation|Installation guide]] and then run through the [[Hermes Agent Quickstart|Quickstart]]. Everything below assumes you have a working installation.

> [!tip] First-time provider setup
> First-time users almost always want `hermes setup --portal` — one OAuth covers a model plus the four Tool Gateway tools (search/image/TTS/browser). See [[Nous Portal]].

## How to Use This Page

- **Know your level?** Jump to the [[Learning Path#By Experience Level|experience-level table]] and follow the reading order for your tier.
- **Have a specific goal?** Skip to [[Learning Path#By Use Case]] and find the scenario that matches.
- **Just browsing?** Check the [[Learning Path#Key Features at a Glance|Key Features]] table for a quick overview of everything Hermes Agent can do.

## By Experience Level

| Level | Goal | Recommended Reading | Time Estimate |
|---|---|---|---|
| **Beginner** | Get up and running, have basic conversations, use built-in tools | [[Installation]] → [[Hermes Agent Quickstart|Quickstart]] → [[CLI Interface|CLI Usage]] → [[Hermes Agent Configuration|Configuration]] | ~1 hour |
| **Intermediate** | Set up messaging bots, use advanced features like memory, cron jobs, and skills | [[Sessions]] → [[Messaging Gateway|Messaging]] → [[Tools & Toolsets|Tools]] → [[Skills System|Skills]] → [[Persistent Memory|Memory]] → [[Scheduled Tasks (Cron)|Cron]] | ~2–3 hours |
| **Advanced** | Build custom tools, create skills, train models with RL, contribute to the project | [[Architecture]] → [[Adding Tools]] → [[Creating Skills]] → [[Contributing]] | ~4–6 hours |

## By Use Case

Pick the scenario that matches what you want to do. Each one links you to the relevant docs in the order you should read them.

### "I want a CLI coding assistant"

Use Hermes Agent as an interactive terminal assistant for writing, reviewing, and running code.

1. [[Installation]]
2. [[Hermes Agent Quickstart|Quickstart]]
3. [[CLI Interface|CLI Usage]]
4. [[Code Execution (Programmatic Tool Calling)|Code Execution]]
5. [[Context Files]]
6. [[Tips & Best Practices|Tips & Tricks]]

> [!tip]
> Pass files directly into your conversation with context files. Hermes Agent can read, edit, and run code in your projects.

### "I want a Telegram/Discord bot"

Deploy Hermes Agent as a bot on your favorite messaging platform.

1. [[Installation]]
2. [[Hermes Agent Configuration|Configuration]]
3. [[Messaging Gateway|Messaging Overview]]
4. [[Telegram Setup]]
5. [[Discord Setup]]
6. [[Voice Mode]]
7. [[Use Voice Mode with Hermes]]
8. [[Security]]

For full project examples, see:
- [[Tutorial - Build a Daily Briefing Bot|Daily Briefing Bot]]
- [[Set Up a Team Telegram Assistant|Team Telegram Assistant]]

### "I want to automate tasks"

Schedule recurring tasks, run batch jobs, or chain agent actions together.

1. [[Hermes Agent Quickstart|Quickstart]]
2. [[Scheduled Tasks (Cron)|Cron Scheduling]]
3. [[Batch Processing]]
4. [[Subagent Delegation|Delegation]]
5. [[Event Hooks|Hooks]]

> [!tip]
> Cron jobs let Hermes Agent run tasks on a schedule — daily summaries, periodic checks, automated reports — without you being present.

### "I want a team of specialist agents"

Create named agents with their own model, memory, skills, routines, and chats, then bring them together in group chats or through `@mentions`.

1. [[Hermes Desktop|Desktop]]
2. [[Agents - Running Multiple Agents|Agents]]
3. [[Agents|Agents view]]
4. [[Scheduled Tasks (Cron)|Cron Scheduling]]
5. [[Connecting Desktop to Many Hermes Instances|Multi-connection Desktop]]

### "I want to build custom tools/skills"

Extend Hermes Agent with your own tools and reusable skill packages.

1. [[Plugins]]
2. [[Build a Hermes Plugin]]
3. [[Tools & Toolsets|Tools Overview]]
4. [[Skills System|Skills Overview]]
5. [[MCP (Model Context Protocol)]]
6. [[Architecture]]
7. [[Adding Tools]]
8. [[Creating Skills]]

> [!tip]
> For most custom tool creation, start with plugins. The [[Adding Tools]]
> page is for built-in Hermes core development, not the usual user/custom-tool path.

### "I want to train models"

Use reinforcement learning to fine-tune model behavior with Hermes Agent's RL training pipeline (powered by [Atropos](https://github.com/NousResearch/atropos)).

1. [[Hermes Agent Quickstart|Quickstart]]
2. [[Hermes Agent Configuration|Configuration]]
3. [Atropos RL Environments](https://github.com/NousResearch/atropos) (external)
4. [[Provider Routing]]
5. [[Architecture]]

> [!tip]
> RL training works best when you already understand the basics of how Hermes Agent handles conversations and tool calls. Run through the Beginner path first if you're new.

### "I want to use it as a Python library"

Integrate Hermes Agent into your own Python applications programmatically.

1. [[Installation]]
2. [[Hermes Agent Quickstart|Quickstart]]
3. [[Using Hermes as a Python Library|Python Library Guide]]
4. [[Architecture]]
5. [[Tools & Toolsets|Tools]]
6. [[Sessions]]

## Key Features at a Glance

Not sure what's available? Here's a quick directory of major features:

| Feature | What It Does | Link |
|---|---|---|
| **Tools** | Built-in tools the agent can call (file I/O, search, shell, etc.) | [[Tools & Toolsets|Tools]] |
| **Skills** | Installable plugin packages that add new capabilities | [[Skills System|Skills]] |
| **Memory** | Persistent memory across sessions | [[Persistent Memory|Memory]] |
| **Agents** | Named specialist agents with persistent chats, routines, group chats, and `@mentions` | [[Agents|Agents view]] |
| **Context Files** | Feed files and directories into conversations | [[Context Files]] |
| **MCP** | Connect to external tool servers via Model Context Protocol | [[MCP (Model Context Protocol)|MCP]] |
| **Cron** | Schedule recurring agent tasks | [[Scheduled Tasks (Cron)|Cron]] |
| **Delegation** | Spawn sub-agents for parallel work | [[Subagent Delegation|Delegation]] |
| **Code Execution** | Run Python scripts that call Hermes tools programmatically | [[Code Execution (Programmatic Tool Calling)|Code Execution]] |
| **Browser** | Web browsing and scraping | [[Browser Automation|Browser]] |
| **Hooks** | Event-driven callbacks and middleware | [[Event Hooks|Hooks]] |
| **Batch Processing** | Process multiple inputs in bulk | [[Batch Processing]] |
| **Provider Routing** | Route requests across multiple LLM providers | [[Provider Routing]] |

## What to Read Next

Based on where you are right now:

- **Just finished installing?** → Head to the [[Hermes Agent Quickstart|Quickstart]] to run your first conversation.
- **Installed and chatting?** → Try [[Your First Week]] to plan a day and draft a message. See [[Memory in Plain English]] to check a saved preference.
- **Completed the Quickstart?** → Read [[CLI Interface|CLI Usage]] and [[Hermes Agent Configuration|Configuration]] to customize your setup.
- **Comfortable with the basics?** → Explore [[Tools & Toolsets|Tools]], [[Skills System|Skills]], and [[Persistent Memory|Memory]] to unlock the full power of the agent.
- **Setting up for a team?** → Read [[Security]] and [[Sessions]] to understand access control and conversation management.
- **Ready to build?** → Jump into the [[Architecture|Developer Guide]] to understand the internals and start contributing.
- **Want practical examples?** → Check out the [[Tips & Best Practices|Guides]] section for real-world projects and tips.

> [!tip]
> You don't need to read everything. Pick the path that matches your goal, follow the links in order, and you'll be productive quickly. You can always come back to this page to find your next step.
