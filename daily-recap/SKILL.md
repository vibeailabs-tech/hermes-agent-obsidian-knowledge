---
name: daily-recap
description: "Tóm tắt việc đã làm lúc giữa ngày và lúc đóng ngày, rồi gửi một tin ngắn."
version: 1.0.0
author: Vibe
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [Cron, Recap, Productivity]
    related_skills: []
---

# Daily recap

Viết một tin ngắn về việc đã xảy ra trong cửa sổ thời gian. Cron gắn sẵn phần gather ở đầu prompt. Tin đó là toàn bộ bằng chứng. Không tự nhắn: câu trả lời cuối được Hermes gửi đi.

## When to Use

- Cron "Daily recap giữa ngày" hoặc "Daily recap đóng ngày" vừa cháy.
- Người dùng nói "tóm tắt hôm nay" hoặc "chạy daily recap".

## Procedure

1. Nếu prompt đã có khối bắt đầu bằng `# daily-recap gather`, dùng khối đó. Không chạy lại script.
2. Nếu chưa có khối đó, chạy đúng một lệnh:

   ```bash
   python3 ~/.hermes/scripts/daily_recap_gather.py
   ```

   Buổi đóng ngày thì thêm `dong`. Buổi giữa ngày thì thêm `giua`. Không đối số thì script tự chọn theo giờ Việt Nam.
3. Đọc `mode`, `title`, `label_date`, và ba mục `sessions`, `kanban`, `cron`.
4. Có dòng `gather_error:` → nói một câu là không đọc được nhật ký, rồi dừng. Không mở `state.db`.
5. Viết tin theo khung dưới. Bỏ mục nào không có dòng dữ liệu. Không viết "không có".
6. `empty: yes` và `mode: giua-ngay` → trả lời đúng một token `[SILENT]`, không thêm chữ.
7. `empty: yes` và `mode: dong-ngay` → trả lời đúng một dòng `Đóng ngày · <label_date>` rồi `Ngày trống.`

Không tạo cron, không sửa phiên, không ghi memory, không đọc `memories/`.

## Output

Giọng tiếng Việt, đủ đọc trên điện thoại. Mỗi gạch đầu dòng là một việc, không phải một câu prompt nguyên văn.

```text
Giữa ngày · 8 thg 12

Làm được
- …

Đang dở
- …

Chưa đụng tới
- …

Một câu
…
```

`title` trong gather là tiêu đề. `label_date` là ngày sau dấu `·`.

- **Làm được** — prompt đã làm xong, thẻ Kanban `done` trong cửa sổ.
- **Đang dở** — phiên còn việc bỏ giữa chừng, thẻ `running`, `review`, `blocked`.
- **Chưa đụng tới** — thẻ `todo` hoặc `ready` không có hoạt động trong cửa sổ. Bỏ mục này khi không có thẻ nào như vậy.
- **Một câu** — `giua-ngay`: việc đáng làm trong buổi chiều. `dong-ngay`: việc để lại ngày mai. Một câu, không phải danh sách.

Mục `cron` chỉ để biết automation nào đã chạy. Một gạch đầu dòng trong Làm được nếu nó là việc của người dùng. Không tóm tắt lại nội dung output của job khác.

## Pitfalls

- 00:00 đã sang ngày mới. Tin đóng ngày dùng `label_date` của gather, không dùng "hôm nay".
- Phiên `cron`, `kanban`, `tool` không nằm trong gather. Đừng kéo chúng vào bằng `hermes sessions list --all`.
- Không bịa việc khi gather trống.

## Verification

- Tin có đúng `title` và `label_date` của gather.
- Giữa ngày trống thì cả câu trả lời là `[SILENT]`.
- Không có lời chào, không có đường dẫn file, không có id phiên.
