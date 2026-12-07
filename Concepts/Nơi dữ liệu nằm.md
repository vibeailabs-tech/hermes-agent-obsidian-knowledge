---
title: Nơi dữ liệu nằm
type: concept
tags:
  - hermes
  - concept
aliases:
  - HERMES_HOME
  - config.yaml
  - .env
  - layout
---

# Nơi dữ liệu nằm

Bản cài script giữ code ở `~/.hermes/hermes-agent/` và dữ liệu ở `~/.hermes/`. `hermes update` sở hữu thư mục code. Đừng sửa code ở đó. Muốn sửa nguồn thì tách checkout: [[Switching to a Source Install]].

| Thứ | File |
|---|---|
| Cấu hình | `config.yaml` |
| Secret | `.env`, hoặc một secret source |
| Token OAuth | `auth.json` |
| Danh tính | `SOUL.md` |
| Memory | `memories/USER.md`, `memories/MEMORY.md` |
| Phiên | `state.db` |
| Profile khác | `profiles/<tên>/` |
| Board | `kanban.db` ở home của gateway |

Thứ tự đè cấu hình và việc mỗi file xuất hiện lúc nào: [[Hermes Agent Configuration]] và [[Tệp nào làm việc gì]].

Backup cả home: [[Backup & Transfer]]. Cài và chỗ installer ghi file: [[Installation]]. Cập nhật: [[Updating & Uninstalling]].
