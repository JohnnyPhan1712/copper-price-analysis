# Kế hoạch việc lớn

Mỗi việc lớn (nhiều phần hoặc nhiều phiên) có một file `YYYY-MM-DD-<ten-viec>.md` trong thư mục này. Agent đọc file khi `docs/agent/progress.md` trỏ tới.

Trạng thái: **ý tưởng** (lời người dùng và câu hỏi cần chốt) → **đang chốt** (hỏi từng câu kèm đề xuất và lựa chọn) → **đã duyệt** (có các bước và tiêu chí kiểm) → **đang làm** → hoàn thành thì xóa. Chưa duyệt thì không làm.

- Kế hoạch từ `architect`, `figure-it-out` hoặc PRD đều lưu tại `docs/agent/plans/` (PRD đặt tên `...-prd.md`), không lưu ở thư mục mặc định của công cụ.
- Xong bước nào đánh dấu `[x]` ngay; cuối phiên cập nhật cả file kế hoạch và dòng trỏ trong `docs/agent/progress.md`.
- Quyết định chốt trong lúc làm ghi vào mục Quyết định của file phương pháp ở `docs/agent/methods/` hoặc vào `docs/agent/decisions.md`.
- Hoàn thành công việc: tóm tắt kết quả vào `docs/agent/progress.md`, rồi xóa file kế hoạch (xem lại bằng `git log -- docs/agent/plans/`).

## Mẫu

```markdown
# <Tên việc>

- Bắt đầu: YYYY-MM-DD · Trạng thái: đang làm bước N/M · Hạn: <nếu có>
- Mục tiêu: <một câu>
- Không làm: <phạm vi loại trừ>

## Các bước
- [ ] 1. <tên bước>
  - Bối cảnh: <đủ để phiên mới đọc vào làm được ngay>
  - File: <các file bị đụng>
  - Xong khi: <tiêu chí và lệnh kiểm tra thật>
- [ ] 2. ...

## Rủi ro
- <rủi ro và cách giảm>
```
