---
title: Profiles
type: concept
tags:
  - hermes
  - concept
aliases:
  - profile
  - nhiều agent
---

# Profiles

Docs gọi một Hermes home là agent. Thư mục vẫn là `~/.hermes/profiles/<tên>/`: config, skill, memory, và secret riêng. Dùng khi muốn tách vai, tách tool, hoặc tách bot.

Một máy mặc định một gateway, chạy từ agent default, phục vụ mọi profile. Profile có tên không có gateway riêng: `coder gateway start` bị từ chối. Gateway tách riêng chỉ khi fleet nằm ở user UNIX khác hoặc `HERMES_HOME` ngoài `profiles/`, và phải cài bằng `--force`.

Cách tạo và chuyển: [[Agents - Running Multiple Agents]]. Lệnh: [[Agent Commands Reference]].

Đóng gói cả một agent để người khác cài: [[Agent Distributions - Share a Whole Agent]].

Nhiều gateway cùng lúc: [[Running Many Gateways at Once]]. Nhiều agent phối hợp trên một board: [[Kanban]].

Giao diện đồng đội, với chat và avatar riêng, nằm ở [[Bot mode]].
