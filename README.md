# Mốc phiên bản — Hermes docs

Mở file này khi cần biết vault đang giữ bản docs nào, hoặc khi trang gốc vừa đổi và cần kéo lại. Đây là file trạng thái của cả bộ tài liệu. `Home.md` là cửa để đọc. File này là cửa để cập nhật.

Phiên bản ở đây là bản docs đã kéo về, không phải bản `hermes --version` trên máy. Hai thứ lệch nhau là bình thường.

## Đang giữ bản nào

| | |
|---|---|
| Kéo ngày | 2026-12-17 |
| File đầy đủ | https://hermesagent.com/docs/llms-full.txt |
| Mục lục | https://hermesagent.com/docs/llms.txt |
| Site gốc | https://hermesagent.com/docs |
| Số trang trong `Docs/` | 259 |
| Số byte `llms-full.txt` | 7173670 |
| SHA256 `llms-full.txt` | `96eb1f0729c8c1573f3b6412dd06636d8a3503c84784d3c0b87f1ac093a4d5f3` |
| SHA256 `llms.txt` | `bc72ee4ac29aa07137880d36d2c423a655412a0441c51c663ebc83f780422b43` |

Hash khớp nghĩa là trang gốc chưa đổi so với vault. Hash lệch nghĩa là phải cập nhật.

Trang skill lẻ (`user-guide/skills/bundled/...`, `skills/optional/...`) không nằm trong file đầy đủ. Link tới chúng để dạng URL ra site, không có note riêng. Đừng coi đó là trang bị thiếu.

## Cái nào được đè, cái nào giữ

| Chỗ | Khi kéo bản mới |
|---|---|
| `Docs/` | Thay bằng nội dung trang gốc |
| `Maps/` | Viết lại từ `llms.txt` |
| `Concepts/` | Giữ. Chỉ sửa ý niệm nào mà trang nguồn đổi quy tắc |
| `Inbox.md`, `Templates/` | Giữ |
| `Home.md` | Giữ danh sách. Sửa dòng ngày nếu câu mở đầu còn ghi ngày kéo |
| `README.md` | Sửa bảng ở trên, thêm một dòng nhật ký |

Ghi chú riêng không viết vào `Docs/`. Lần kéo sau đè cả thư mục đó.

## Kiểm tra có bản mới không

```bash
curl -fsSL https://hermesagent.com/docs/llms-full.txt -o /tmp/hermes-llms-full.txt
curl -fsSL https://hermesagent.com/docs/llms.txt -o /tmp/hermes-llms.txt
shasum -a 256 /tmp/hermes-llms-full.txt /tmp/hermes-llms.txt
```

So hai hash với bảng phía trên.

- Khớp cả hai: dừng. Vault đang đúng bản.
- Chỉ lệch `llms.txt`: mục lục đổi (thêm, xoá, hoặc sửa câu mô tả). Vẫn tải `llms-full.txt` vì nội dung trang có thể đổi theo.
- Lệch `llms-full.txt`: có trang đổi nội dung. Làm bước cập nhật.

Xem trang nào thêm hoặc mất: so các URL trong `llms.txt` mới với các link trong `Maps/`.

## Cập nhật vault

1. Tải hai file ở bước trên. Đếm trang trong file đầy đủ: mỗi trang bắt đầu bằng dòng `<!-- source: apps/docs/content/en/... -->`.
2. Với từng trang đổi hoặc thêm: lấy phần sau comment nguồn, bỏ khối `<head>`, bỏ dòng `# ` lặp ngay đầu trang, bỏ `---` cuối trang.
3. Link tương đối tới file `.md` / `.mdx` khác trong docs đổi thành `[[Tên note]]`. Tên note là tiêu đề `#` đầu trang. Ký tự `:` và `/` trong tên file đổi thành ` - `. Trang không có trong file đầy đủ thì để URL tuyệt đối `https://hermes-agent.nousresearch.com/docs/...`.
4. `:::tip Tiêu đề` đổi thành callout Obsidian:

   ```markdown
   > [!tip] Tiêu đề
   > nội dung
   ```

   Dạng `:::warning[Tiêu đề]` cũng vậy. `caution` thành `warning`.
5. Ghi vào `Docs/`, đúng thư mục đang dùng (Getting Started, Using Hermes, Features, Messaging, Guides, Developer Guide, Reference, Integrations, Stories). Không đụng `Concepts/`, `Inbox.md`, `Templates/`.
6. Trang biến mất khỏi `llms.txt`: xoá note trong `Docs/` và dòng của nó trong `Maps/`. Nếu một ý niệm trong `Concepts/` còn trỏ tới note đó, sửa ý niệm.
7. Viết lại `Maps/` cho khớp mục lục mới. Mỗi mục `##` của `llms.txt` là một bản đồ.
8. Đọc lại các ý niệm trỏ vào trang vừa đổi. Bắt buộc xem lại `Tệp nào làm việc gì`, `Tools và MCP`, và `Nơi dữ liệu nằm` nếu trang nguồn của chúng nằm trong diff.
9. Sửa bảng **Đang giữ bản nào**: ngày kéo, số trang, số byte, hai hash.
10. Thêm một dòng vào nhật ký bên dưới.

## Nguồn và giấy phép

`Docs/` là bản chuyển từ tài liệu Hermes Agent của Nous Research, kho [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent), giấy phép MIT. Bản quyền docs gốc: Copyright (c) 2025 Nous Research. Toàn văn giấy phép nằm ở `LICENSE`.

`Concepts/`, `Maps/`, `Home.md`, và file này là ghi chú sắp xếp lại trên bộ docs đó.

## Nhật ký kéo docs

- 2026-12-17 — 259 trang. Thêm Your First Week, Memory in Plain English, Hermes Mobile, Advanced settings. Note Nemotron bỏ chữ "free" trong tên; alias cũ giữ. Đã đọc lại Tệp nào làm việc gì, Tools và MCP, và Nơi dữ liệu nằm: bảng file và đường dẫn vẫn khớp trang nguồn. Sửa Profiles vì trang agent đổi quy tắc gateway (một gateway mỗi máy). Sửa Tools và MCP vì tool search giờ mặc định `auto`. Hash nằm ở bảng trên.
- 2026-12-14 — 255 trang. Thêm Desktop Rig. 124 trang đổi nội dung so với bản 09/12; nhiều trang kênh chat đổi tiêu đề thành Setup, Kanban thành Kanban — Multi-Agent Collaboration. Đã đọc lại Tệp nào làm việc gì, Tools và MCP, và Nơi dữ liệu nằm: quy tắc trong ba ý niệm vẫn khớp trang nguồn. Hash nằm ở bảng trên.
- 2026-12-09 — 254 trang. Thêm Execution on This Computer và Webapp Authentication. Một số tiêu đề Bot/Profile đổi thành Agent. Hash nằm ở bảng trên.
- 2026-12-07 — bản đầu. 252 trang. Hash của bản đó: full `e2dc25899d7e7908ae6b6ad994de1d5e115324a1ad80f00a7e835fb715d31d54`, mục lục `c25f1f59fffe9074e2031088db2a4b10c42e8ce8e00b0ad4d2cae6e4d989082d`.
