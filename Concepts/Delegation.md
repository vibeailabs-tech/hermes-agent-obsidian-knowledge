---
title: Delegation
type: concept
tags:
  - hermes
  - concept
aliases:
  - subagent
  - delegate_task
---

# Delegation

`delegate_task` mở agent con, context riêng, toolset bị giới hạn, terminal riêng. Dùng cho các nhánh chạy song song trong một phiên. Mặc định tối đa 10 tiến trình con.

Trang tính năng: [[Subagent Delegation]]. Khi nào dùng: [[Delegation & Parallel Work]].

Việc phải sống qua restart, hoặc phải dừng để người duyệt, đi bằng [[Kanban]], không bằng delegation.

Gộp nhiều bước tool vào một lượt model thì dùng `execute_code`: [[Code Execution (Programmatic Tool Calling)]].
