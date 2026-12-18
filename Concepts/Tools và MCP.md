---
title: Tools và MCP
type: concept
tags:
  - hermes
  - concept
aliases:
  - toolset
  - MCP
  - tools
---

# Tools và MCP

Tool là hàm agent gọi được. Toolset là nhóm tool, bật theo nền tảng. `all` không có nghĩa là mọi tool, kể cả những tool phải bật riêng.

Bản đồ tool: [[Tools & Toolsets]]. Tra cứu từng tool: [[Built-in Tools Reference]]. Tra cứu toolset: [[Toolsets Reference]]. Tool search bật mặc định (`tools.tool_search.enabled: auto`) khi phiên có tool bị hoãn, để schema MCP và plugin không chiếm context mỗi lượt: [[Tool Search]].

MCP nối server tool bên ngoài, và lọc được tool nào được nạp: [[MCP (Model Context Protocol)]]. Làm thật: [[Use MCP with Hermes]]. Khóa cấu hình: [[MCP Config Reference]].

Viết tool mới trong lõi: [[Adding Tools]]. Viết plugin có tool: [[Build a Hermes Plugin]].

Bốn tool cổng Nous (tìm web, sinh ảnh, TTS, browser) bật bằng một lần `hermes setup --portal`: [[Nous Portal]] và [[Nous Tool Gateway]].
