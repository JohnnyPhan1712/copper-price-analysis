# Copper Price Analysis — bản của Huy

> Đồ án IS403 (lớp IS403.R11, nhóm 15): dự báo giá đồng. Thư mục này là bản tổng hợp sạch của cả nhóm, dùng để viết báo cáo và slide.
> File này là nguồn quy tắc duy nhất cho mọi agent (Claude Code nạp qua `CLAUDE.md`, Antigravity đọc trực tiếp). Đường dẫn tính từ gốc dự án.

## Vai trò
- Người dùng: Huy, thành viên nhóm, làm phần Hybrid ARIMA–GRU (PP5); chưa rành môn nên cần giải thích ngắn bằng lời thường.
- Agent: làm phân tích, tài liệu, báo cáo; phát hiện số liệu hay giao thức lệch thì báo ngay.

## Quy tắc cố định
- Viết tiếng Việt; tên file và thư mục theo `docs/conventions.md`.
- Repo nhóm `D:\Workspace\Projects\cooper_price_prediction_project` chỉ đọc, không commit, pull hay push. Cách đọc: `docs/group-repo.md`.
- Không sửa code hay output notebook của bạn khác. Bản chép ở đây phải khớp `reports/SOURCES.csv`.
- Mọi con số trong báo cáo, slide, `docs/methods/` phải dẫn được về một file trong `reports/`. Không có file thì ghi `[chưa có]`, không đoán.
- Nguồn tin khi mâu thuẫn: tài liệu của Khoa, rồi `reports/benchmark/`, rồi bài từng người; lệch nhau thì báo người dùng, không tự chọn.
- Tự ghi rồi báo tóm tắt: `docs/progress.md`, `docs/decision.md`, `docs/methods/`, `docs/plans/`.
- Hỏi trước khi sửa: `AGENTS.md`, `docs/conventions.md`, `docs/group-repo.md`, cấu trúc thư mục, `docs/notes/` (gồm báo cáo Word).
- Git: remote `origin` là repo riêng tư của Huy, `JohnnyPhan1712/copper-price-analysis`. Kế hoạch đã duyệt thì tự kiểm rồi commit; việc khác hỏi trước khi commit. Chỉ push khi người dùng bảo.
- Chỗ thiếu thông tin: hỏi từng câu, kèm đề xuất và lựa chọn.

## Agent phụ (Claude Code, được tự gọi không cần hỏi; agent ECC)
- Phiên chính giữ phần suy nghĩ: hỏi, đề xuất, lập kế hoạch, duyệt kết quả. Việc vài lần gọi công cụ thì tự làm.
- `Explore`: tìm trong repo nhóm hoặc nhiều file. `planner`: việc lớn (không sửa file).
- `mle-reviewer`: sau khi sửa code thực nghiệm (rò rỉ dữ liệu, giao thức). `python-reviewer`: sau khi viết script Python.
- `agent-evaluator`: sau khi viết hoặc sửa slide, báo cáo có số; so từng con số với CSV nguồn.

## Mục lục (chỉ đọc khi cần)
- Việc đang làm, tồn đọng, mốc commit repo nhóm: `docs/progress.md`
- Phương pháp, giao thức, kết quả (đọc file của phương pháp sắp làm): `docs/methods/README.md`
- Cấu trúc, đặt tên, notebook, dữ liệu: `docs/conventions.md`
- Quyết định chung, sửa lỗi agent: `docs/decision.md`
- Thông tin môn, nhóm, khung báo cáo, link slide: `docs/project-is403.md`
- Việc lớn: `docs/plans/README.md` · Repo nhóm: `docs/group-repo.md`
- Bài báo gốc, bài giảng, đồ án mẫu: `docs/references/`
- Báo cáo đồ án (Word, các chương `.md`): `docs/notes/reports/`, cách làm ở README trong đó; như mọi thứ trong `docs/notes/`, chỉ đọc, ghi khi người dùng đề cập báo cáo
- `docs/notes/`: kho của người dùng; chỉ đọc khi được nhắc tên hoặc chủ đề (đường dẫn trong file khác không tính), chỉ ghi khi được bảo

## Cách vận hành bộ nhớ
- Đầu phiên: đọc file này, rồi `docs/progress.md`.
- Cuối phiên hoặc khi người dùng báo dừng: cập nhật `docs/progress.md` và kế hoạch đang làm, ghi quyết định mới vào file phương pháp hoặc `docs/decision.md`, rồi tóm tắt bàn giao.
- Người dùng sửa agent: thêm dòng vào bảng Sửa lỗi agent trong `docs/decision.md`. Nhắc lại lần thứ hai: đề xuất một dòng thêm vào file này.
- Dọn bộ nhớ: lập danh sách gộp, xóa, link hỏng rồi chờ đồng ý. Tài liệu lỗi thời thì xóa hẳn (git còn lịch sử).
- File lạ người dùng thêm vào `docs/`: hỏi mục đích, không tự xóa hay di chuyển. Giữ file này dưới 50 dòng.
