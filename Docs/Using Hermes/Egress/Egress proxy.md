---
title: "Egress proxy"
type: source
tags:
  - hermes
  - source
  - using-hermes
source: "https://hermes-agent.nousresearch.com/docs/user-guide/egress"
aliases:
  - "egress"
description: "Optional outbound credential-injection firewall for remote terminal sandboxes. The sandbox only ever holds opaque proxy tokens; real API keys never leave the host."
---

# Egress proxy

Optional outbound credential-injection firewall for remote terminal sandboxes. The sandbox only ever holds opaque proxy tokens; real API keys never leave the host.

- [[Egress credential-injection proxy (iron-proxy)|iron-proxy]] — single-binary TLS-intercepting proxy from [ironsh/iron-proxy](https://github.com/ironsh/iron-proxy), lazy-installed and managed by `hermes egress`.
