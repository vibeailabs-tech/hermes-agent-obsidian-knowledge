---
title: Vòng học
type: concept
tags:
  - hermes
  - concept
aliases:
  - learning loop
  - self-improving
---

# Vòng học

Hermes giữ được việc đã học vì bốn lớp chạy cùng nhau, không vì một file nhớ duy nhất.

| Lớp | Giữ cái gì | Note |
|---|---|---|
| Memory | Fact về người dùng và môi trường, đóng băng lúc mở phiên | [[Persistent Memory]] |
| Skills | Quy trình làm được việc, nạp khi cần | [[Skills System]] |
| Curator | Skill agent tự tạo: đếm lần dùng, đánh dấu cũ, lưu trữ | [[Curator]] |
| Session search | Tìm lại hội thoại cũ bằng FTS5, không nhét cả lịch sử vào prompt | [[Sessions]] |

Nhà cung cấp bộ nhớ ngoài (Honcho, Mem0, và các plugin khác) nằm cạnh memory mặc định, không thay các file ở `~/.hermes/memories/`. Xem [[Memory Providers]] và [[Honcho Memory]].

Skill tương thích agentskills.io, nên mang sang chỗ khác được. Cách viết: [[Creating Skills]]. Cách tìm và cài: [[Working with Skills]].
