---
title: Phiên làm việc
type: concept
tags:
  - hermes
  - concept
aliases:
  - phiên
  - session
---

# Phiên làm việc

Mỗi cuộc hội thoại là một phiên, lưu lại để resume và tìm kiếm. Phiên gắn với nền tảng: CLI và Telegram không dùng chung một lịch sử.

Cơ chế lưu, resume, tìm: [[Sessions]]. Khi file WAL của `state.db` bị process khác giữ: [[Session storage recovery]]. Bên trong cách ghi: [[Session Storage]] và [[State database and FTS recovery]].

Memory không cập nhật trong prompt của phiên đang mở. Xem [[Memory]].
