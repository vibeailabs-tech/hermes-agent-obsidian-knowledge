---
title: Memory
type: concept
tags:
  - hermes
  - concept
aliases:
  - bộ nhớ
  - persistent memory
---

# Memory

Bộ nhớ mặc định là hai file do agent viết: `USER.md` và `MEMORY.md`, trong `~/.hermes/memories/`. Cả hai vào prompt như một ảnh chụp lúc phiên bắt đầu. Sửa giữa phiên thì phiên sau mới thấy trong prompt. Phiên gateway đang mở thì `hermes sessions refresh-prompts` đưa file mới vào lượt kế tiếp: [[Sessions#Refresh Prompts After an Agent Update]].

Cách nhớ, cổng `write_approval`, và vì sao agent tưởng như quên: [[Persistent Memory]] và [[Troubleshooting - My Agent Feels Dumber]].

Muốn bộ nhớ ngoài (Honcho, Mem0, và các provider khác): [[Memory Providers]]. Honcho riêng: [[Honcho Memory]]. Cách viết một provider: [[Building a Memory Provider Plugin]].

Tìm lại hội thoại cũ không đi qua hai file này. Đó là session search: [[Sessions]].
