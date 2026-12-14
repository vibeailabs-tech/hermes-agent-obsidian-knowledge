---
title: Daily recap
type: idea
tags:
  - hermes
  - idea
---

# Daily recap

Hai lần một ngày, Hermes nhìn lại việc đã xảy ra rồi gửi một tin ngắn vào chat. 12:00 là mạch giữa ngày. 00:00 là đóng ngày vừa xong.

Không cần plugin, không cần app riêng. Một skill giữ quy trình. Một cron job gọi skill đó. Phần trả lời của agent được Hermes gửi đi — agent không tự nhắn.

Nguồn: [[Cron]], [[Scheduled Tasks (Cron)]], [[Sessions]], [[Kanban — Multi-Agent Collaboration]].

## Hình dạng

| Mảnh | Việc |
|---|---|
| Skill `daily-recap` | Nói agent đọc nguồn nào, bỏ nguồn nào, và viết tin theo khung cố định |
| Script `daily_recap_gather.py` | Đọc nhật ký, in một khối ngắn. Cron gắn khối đó vào prompt |
| Hai cron | `0 12 * * *` giữa ngày, `0 0 * * *` đóng ngày. Cùng múi `Asia/Ho_Chi_Minh` |
| `deliver: inbox` | Máy này chưa có kênh chat. Tin vào Inbox của Hermes Desktop |

Lệnh tạo, khi đã có skill và đã chọn kênh:

```bash
hermes cron create "0 12 * * *" \
  "Viết tin daily-recap từ khối gather đã gắn. Đừng chạy lại script." \
  --skill daily-recap \
  --script daily_recap_giua.py \
  --timezone Asia/Ho_Chi_Minh \
  --reasoning-effort low \
  --no-wrap-response \
  --name "Daily recap giữa ngày" \
  --deliver inbox

hermes cron create "0 0 * * *" \
  "Viết tin daily-recap từ khối gather đã gắn. Đừng chạy lại script." \
  --skill daily-recap \
  --script daily_recap_dong.py \
  --timezone Asia/Ho_Chi_Minh \
  --reasoning-effort low \
  --no-wrap-response \
  --name "Daily recap đóng ngày" \
  --deliver inbox
```

`daily at noon` không phải lịch hợp lệ. Hermes chỉ nhận cron, khoảng lặp, hoặc mốc thời gian. Múi giờ gắn trên job để khỏi lệ thuộc `timezone:` trong `config.yaml`.

Gắn model rẻ và reasoning thấp cho job này. Hai lần một ngày, mỗi lần chỉ viết một tin ngắn. Pin bằng `hermes cron edit <id> --model … --provider …` và `--reasoning-effort low`.

## Cửa sổ thời gian

Một job, hai nghĩa. Skill nhìn giờ lúc cháy rồi chọn cửa sổ. Không tách hai job, vì quy trình đọc nguồn là một.

| Lúc cháy | Cửa sổ | Tiêu đề tin |
|---|---|---|
| 12:00 | Hôm nay, từ 00:00 đến lúc cháy | Giữa ngày |
| 00:00 | Ngày lịch vừa kết thúc, cả 24 giờ | Đóng ngày |

00:00 là ngày mới. Nếu prompt chỉ nói "hôm nay", cửa sổ trống và tin sẽ báo không làm gì. Skill phải nói rõ: giờ 0 thì lùi một ngày lịch.

## Đọc gì

Chỉ đọc. Cron này không sửa phiên, không tạo job khác (cron cũng không được tạo cron), không ghi memory.

1. **Phiên** — `hermes sessions list` rồi, với phiên có hoạt động trong cửa sổ, `hermes sessions export --format md --only user-prompts`. ID phiên bắt đầu bằng `YYYYMMDD_HHMMSS`, đủ để lọc sơ. Lấy prompt của bạn và tiêu đề phiên, không kéo cả transcript. Bỏ chính phiên cron của job này.
2. **Kanban** — `hermes kanban list` cho thẻ xong hoặc còn kẹt trong cửa sổ. Bỏ qua nếu máy không có board.
3. **Cron khác** — output trong `~/.hermes/cron/output/` của các job đã cháy trong cửa sổ, chỉ để biết automation nào đã chạy. Không tóm tắt lại nội dung dài của chúng.

Git log các repo là lớp sau. Lần đầu chưa cần, vì phiên đã kể phần lớn việc đang làm.

Đừng đọc `memories/MEMORY.md` để trả lời "hôm nay làm gì". Memory là fact đã chắt, cập nhật không theo từng phiên đang mở. Đừng mở `state.db` bằng sqlite: gateway là nơi ghi duy nhất, file đang bị giữ.

## Tin gửi đi

Ngắn, đọc trên điện thoại được. Cùng một khung cho cả hai lần:

```text
Giữa ngày · 8 thg 12

Làm được
- …

Đang dở
- …

Chưa đụng tới
- … (chỉ khi có thẻ Kanban hoặc việc bạn nói sẽ làm mà không thấy trong phiên)

Một câu
…
```

"Một câu" lúc 12:00 là việc đáng làm trong buổi chiều. Lúc 00:00 là việc để lại cho ngày mai. Không có số liệu thì bỏ mục đó, đừng viết "không có".

12:00 mà cửa sổ trống: trả lời đúng `[SILENT]`. Hermes vẫn lưu output trong `~/.hermes/cron/output/` nhưng không gửi tin. 00:00 mà trống vẫn gửi một dòng "Ngày trống." để biết job còn sống.

## Đã dựng

Folder này là cả gói: `SKILL.md` cạnh `scripts/`. Bản đang chạy nằm ở `~/.hermes/skills/productivity/daily-recap/` và `~/.hermes/scripts/`. Script gather chạy read-only trên `state.db` và `kanban.db`. Phiên `cron`, `kanban`, `tool` bị bỏ. Thẻ todo cũ không bị kể là việc của hôm nay. Chỉ thẻ tạo trong cửa sổ mà chưa ai đụng mới vào mục chưa đụng tới.

Hai job, không phải một, để lần cháy bù sau nửa đêm vẫn đóng đúng ngày hôm trước. Script `daily_recap_giua.py` và `daily_recap_dong.py` ép cửa sổ.

Kênh nhận là Inbox. Gắn Telegram sau thì sửa job bằng `hermes cron edit <id> --deliver telegram`. Git log các repo vẫn để lớp sau.
