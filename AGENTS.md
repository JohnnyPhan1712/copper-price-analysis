# Quy tắc cho agent

Dùng chung cho Claude Code và Antigravity. Đường dẫn tính từ gốc dự án.

## Nguyên tắc chung
- Trước khi sửa file bộ nhớ/tài liệu: liệt kê thay đổi dự kiến, chỉ sửa khi người dùng đồng ý.
- Gặp chỗ mâu thuẫn hay thiếu thông tin: hỏi, không tự quyết.

## Đầu mỗi phiên
Đọc `docs/in-progress.md`, `docs/decision.md`, `docs/project-is403.md`. Có làm task thực nghiệm/báo cáo thì kiểm tra repo nhóm theo `docs/rules/group-repo.md`.

## Khi nào cập nhật bộ nhớ
- Người dùng sửa agent → thêm mục loại sửa-lỗi vào `docs/decision.md`.
- Người dùng ra quyết định → thêm mục loại quyết-định vào `docs/decision.md`.
- Xong một việc → bỏ khỏi `docs/in-progress.md`; ghi vào `decision.md` nếu đáng nhớ.
- Người dùng phải nhắc một điều lần thứ hai → đề xuất một dòng thêm vào file này, chỉ thêm khi đồng ý.
Kiểm tra trùng trong `decision.md` trước khi thêm mục mới.

`docs/notes/` là kho của người dùng: chỉ đọc khi người dùng nhắc tên file/chủ đề, chỉ ghi khi được bảo (đường dẫn trong `in-progress.md`, `decision.md` không tính là nhắc).

## Giữ file này gọn
Mỗi khi thêm gì vào file này, nếu file dài quá 50 dòng thì đề nghị người dùng rút gọn trước, và chỉ rút gọn khi người dùng đồng ý. Cách rút gọn: `docs/rules/condense-agents.md`.

## Làm việc cụ thể — đọc file tương ứng
- Dọn bộ nhớ (gộp, đánh dấu cũ, chuyển việc xong): `docs/rules/memory-cleanup.md`
- Người dùng tự thêm gì vào `docs/` / cập nhật tài liệu cho đồng bộ: `docs/rules/docs-sync.md`
- Vừa cài skill mới (kể cả qua find-skills): `docs/rules/skills.md`
- Viết báo cáo, sửa template Word, cập nhật .docx: `docs/rules/report.md`
- Tạo hoặc đổi tên file/thư mục: `docs/rules/naming.md`
- Task mới / làm rõ task: `docs/tasks/README.md` — chỉ thực hiện task `ready`
- Đọc/so với repo nhóm, chép bài vào `huy task/`: `docs/rules/group-repo.md`
