---
title: Tệp nào làm việc gì
type: concept
tags:
  - hermes
  - concept
aliases:
  - SOUL.md
  - USER.md
  - MEMORY.md
  - AGENTS.md
  - .hermes.md
---

# Tệp nào làm việc gì

Mỗi file markdown một việc. Nhầm file là lý do agent "quên" hoặc không mang được tính cách sang dự án khác. Bảng đầy đủ nằm ở [[Which File Does What]].

| File | Việc | Ai viết | Thấy lúc nào |
|---|---|---|---|
| `SOUL.md` | Danh tính: giọng, cách nói, điều nên tránh | Bạn | Đầu system prompt, mọi phiên. Nằm ở `~/.hermes/SOUL.md`, không nằm trong thư mục dự án |
| `USER.md` | Bạn là ai | Agent, qua tool `memory` | Snapshot đóng băng lúc mở phiên |
| `MEMORY.md` | Việc agent đã học về môi trường và quy ước | Agent, qua tool `memory` | Snapshot đóng băng lúc mở phiên |
| `.hermes.md` hoặc `HERMES.md` | Luật của dự án, ưu tiên cao nhất | Bạn | Lúc mở phiên, từ thư mục làm việc |
| `AGENTS.md` | Luật của dự án khi không có `.hermes.md` | Bạn | Cùng lúc. Bản trong thư mục con được nhặt thêm khi agent đi vào đó |

Chỉ một loại file dự án được nạp trong một phiên. Thứ tự: `.hermes.md`, rồi `AGENTS.md`, rồi `CLAUDE.md`, rồi `.cursorrules`. `SOUL.md` luôn nạp riêng, không nằm trong chuỗi đó.

Fact lưu giữa phiên có trên đĩa ngay, nhưng chưa vào prompt cho đến phiên sau. Đó là snapshot đóng băng, để giữ prefix cache. Phiên gateway đang mở có thể nhận file mới ở lượt kế tiếp bằng `hermes sessions refresh-prompts`, không cần phiên mới. Chi tiết: [[Persistent Memory]] và [[Sessions#Refresh Prompts After an Agent Update]].

Đừng bỏ fact về bạn vào `SOUL.md`. `SOUL.md` là agent là ai. `USER.md` là bạn là ai. Xem [[Personality & SOUL.md]] và [[Use SOUL.md with Hermes]].
