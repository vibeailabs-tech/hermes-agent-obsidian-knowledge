---
title: Gateway
type: concept
tags:
  - hermes
  - concept
aliases:
  - messaging gateway
  - cửa chat
---

# Gateway

Process giữ kết nối ra các kênh chat và đẩy việc cho profile. Đóng cửa sổ CLI không làm gateway dừng.

Tổng quan kênh: [[Messaging Gateway]]. Bản đồ từng kênh nằm ở [[Kênh nhắn tin]].

Bên trong: boot, quyền người dùng, routing phiên: [[Gateway Internals]]. Vòng đời phiên: [[Gateway Session Lifecycle]]. Một gateway cho mọi profile: [[Multiplexing Gateway Internals]] và [[Running Many Gateways at Once]].

Relay khi connector giữ credential của nền tảng: [[Hermes Relay]].
