# Kế hoạch việc lớn

Mỗi việc lớn (nhiều phần, nhiều phiên) một file `YYYY-MM-DD-<ten-viec>.md`. Agent đọc khi `docs/progress.md` trỏ tới.

Trạng thái: **ý tưởng** (lời người dùng + câu hỏi cần chốt) → **đang chốt** (hỏi từng câu, skill `grilling`) → **đã duyệt** (có các bước) → **đang làm** → xong thì xóa. Chưa duyệt thì không làm.

- PRD (`/prp-prd`) và kế hoạch của ECC (`planner`, `/prp-plan`, `blueprint`) cũng lưu ở đây, không lưu `.claude/PRPs/`.
- Xong bước nào đánh dấu `[x]` ngay; cuối phiên cập nhật cả file này lẫn `progress.md`.
- Quyết định chốt trong lúc làm ghi vào file phương pháp hoặc `docs/decision.md`.
- Xong: tóm tắt vào `progress.md`, xóa file kế hoạch (xem lại: `git log -- docs/plans/`).
- Task cũ t001–t003 (đã xong) lưu ở `docs/notes/archived/tasks/`.

## Mẫu
```markdown
# <Tên việc>
- Bắt đầu: YYYY-MM-DD · Trạng thái: … · Hạn: …
- Mục tiêu: <một câu>
- Không làm: <phạm vi loại trừ>

## Các bước
- [ ] 1. <tên bước>
  - Bối cảnh: <đủ để phiên mới làm được ngay>
  - File: <file bị đụng>
  - Xong khi: <tiêu chí, cách kiểm>

## Rủi ro
- <rủi ro và cách giảm>
```
