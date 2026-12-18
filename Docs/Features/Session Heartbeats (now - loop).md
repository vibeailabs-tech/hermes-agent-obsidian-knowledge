---
title: "Session Heartbeats (now `/loop`)"
type: source
tags:
  - hermes
  - source
  - features
source: "https://hermes-agent.nousresearch.com/docs/user-guide/features/heartbeat"
aliases:
  - "heartbeat"
  - "Session Heartbeats"
  - "Session Heartbeats (now `/loop`)"
description: "/heartbeat retired into /loop: /heartbeat every 10m X is now /loop 10m X --later --forever."
---

# Session Heartbeats (now `/loop`)

`/heartbeat` (alias `/hb`) retired into [[Recurring Loops ( - loop)|`/loop`]]. Typing it runs nothing and answers:

```
`/heartbeat` is now `/loop … --later --forever`.
```

A heartbeat is a loop whose first run waits one interval and that has no run limit:

| Old | New |
|---|---|
| `/heartbeat every 10m Check the deployment` | `/loop 10m Check the deployment --later --forever` |
| `/heartbeat` or `/heartbeat status` | `/loop status` |
| `/heartbeat pause` / `/heartbeat resume` | `/loop pause` / `/loop resume` |
| `/heartbeat clear` | `/loop stop` (or `/loop off`) |

The interval spellings `/heartbeat` accepted (`90s`, `10min`, `1.5h`, `2hours`, `1d`) work in `/loop` too. A fixed-interval `/loop` tick that comes due while a reply is running waits its turn behind that reply, as a heartbeat did.

## Heartbeats you already set

A heartbeat saved before the change keeps firing, uncapped, on its old schedule. `/loop status` shows it as a loop:

```
↻ Loop (active, every 10m, no limit, next in 4m): Check the deployment
```

`/loop pause`, `/loop resume` and `/loop stop` act on it while the session has no `/loop` of its own.

See [[Recurring Loops ( - loop)|Recurring Loops]] for everything `/loop` does, and [[Scheduled Tasks (Cron)|`hermes cron`]] for durable schedules that run outside a conversation.
