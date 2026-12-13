# Copper Price Analysis (IS403 Nhóm 15)

> Đồ án IS403.R11 nhóm 15: dự báo giá đồng. Bản tổng hợp sạch của cả nhóm dùng để đối chiếu thực nghiệm và xuất sản phẩm nộp.
> File này là nguồn quy tắc duy nhất cho mọi agent (Claude Code nạp qua `CLAUDE.md`, Antigravity và Codex đọc trực tiếp).

## Vai trò
- Người dùng: Huy, thành viên nhóm làm phần Hybrid ARIMA–GRU (PP5), cần giải thích ngắn bằng lời thường.
- Agent: làm phân tích, tài liệu, báo cáo, kiểm chứng bằng chạy thật; phát hiện lệch số liệu hoặc giao thức thì báo ngay.

## Quy tắc cố định
- Viết tiếng Việt; đặt tên tiếng Anh không dấu (`snake_case` cho code, `reports/`, `paper/`, `tests/`; `kebab-case` cho `docs/agent/`).
- Repo nhóm `D:\Workspace\Projects\cooper_price_prediction_project` chỉ đọc, không commit, pull hay push (quy trình đồng bộ ở skill `sync-group-repo`).
- Không sửa code hoặc output notebook của thành viên khác. Mọi file chép từ repo nhóm phải khớp `reports/SOURCES.csv`.
- Mọi con số trong báo cáo, slide và `docs/agent/methods/` phải dẫn về một file trong `reports/`. Thiếu nguồn thì ghi `[chưa có]`, không đoán.
- Thứ tự tin cậy khi mâu thuẫn: tài liệu của Khoa, rồi `reports/evaluation/grouped_comparison/` và `reports/benchmark/`, cuối cùng là bài từng người. Lệch nhau thì báo người dùng, không tự chọn.
- Tự ghi rồi báo tóm tắt: `docs/agent/progress.md`, `docs/agent/decisions.md`, `docs/agent/methods/`, `docs/agent/plans/`.
- Hỏi trước khi sửa: `AGENTS.md` và cấu trúc thư mục gốc.
- Git: remote `origin` là repo riêng tư `JohnnyPhan1712/copper-price-analysis`. Kế hoạch đã duyệt thì tự kiểm rồi commit; việc khác hỏi trước khi commit. Thay đổi trong `docs/notes/` luôn đưa theo chung. Chỉ push khi người dùng yêu cầu.
- Thiếu thông tin hoặc gặp file đầu vào nặng (PDF, DOCX, ZIP): hỏi từng câu kèm đề xuất và lựa chọn thay vì đọc tràn ngữ cảnh.

## Quy trình pstack và skill (Claude Code, Antigravity, Codex)
- Làm theo `pstack` và `johnny-mode`: nêu mục tiêu cùng thay đổi nhỏ nhất trước khi làm; chứng minh kết quả bằng chạy thật.
- Phiên chính giữ phần suy nghĩ: hỏi người dùng, chọn phương án, lập kế hoạch, duyệt kết quả. Việc nhiều bước hoặc nhiều phiên dùng `architect` hoặc `figure-it-out`, lưu kế hoạch ở `docs/agent/plans/`.
- Tìm kiếm nhiều file dùng subagent khám phá. Rà thiết kế hoặc lỗi dùng `interrogate`; kiểm số liệu đo dùng `benchmark-checklist`; rà tài liệu dùng `technical-writing` và `unslop`; xử lý Word/Excel dùng `docx`/`xlsx`; bàn giao phiên dùng `handoff`.
- Skill riêng của dự án nằm ở `.claude/skills/` (nối junction `.agents/skills`): `verify-project` (chạy `python tests/verify_repo.py` sau mọi thay đổi trước khi báo xong) và `sync-group-repo` (đồng bộ repo nhóm).
- Khi người dùng nhắc lại cùng một lỗi từ lần thứ hai trở đi: đề xuất 1 dòng vào `AGENTS.md` hoặc dùng `/correct` để chuyển thành kiểm tra tự động trong `tests/verify_repo.py`.

## Mục lục (chỉ đọc khi cần)
- `docs/agent/`: tài liệu agent tự đọc và cập nhật gồm `progress.md` (tiến độ, tồn đọng, mốc commit), `decisions.md` (quyết định chung, sửa lỗi agent), `methods/` (đặc tả sống từng phương pháp và giao thức dữ liệu), `plans/` (kế hoạch việc lớn).
- `docs/inputs/`: tài liệu đầu vào ban đầu (`base-paper/`, `lectures/`, `samples/`, `templates/`), chỉ đọc khi liên quan trực tiếp tới nhiệm vụ.
- `docs/notes/`: kho ghi chú tự do của người dùng; agent không đọc hay sửa trừ khi được yêu cầu rõ, khi commit/push luôn đưa theo chung.
- Thư mục gốc tách rõ mã nguồn thực nghiệm (`data/`, `notebooks/`, `reports/`, `tests/`) với sản phẩm nộp (`paper/` và các sản phẩm khác khi phát sinh).

## Cách vận hành bộ nhớ
- Đầu phiên: đọc `AGENTS.md`, rồi `docs/agent/progress.md`.
- Cuối phiên hoặc khi người dùng báo dừng: cập nhật `docs/agent/progress.md`, kế hoạch đang làm ở `docs/agent/plans/`, ghi quyết định mới vào `docs/agent/methods/` hoặc `docs/agent/decisions.md`, rồi xuất tóm tắt bàn giao.
- Người dùng sửa agent: thêm dòng vào bảng Sửa lỗi agent trong `docs/agent/decisions.md`.
- Tài liệu lỗi thời hoặc sai thì xóa hẳn (git còn lịch sử), không giữ thư mục `archived/`.
- Giữ `AGENTS.md` dưới 50 dòng; không viết quy tắc vào `CLAUDE.md`.
