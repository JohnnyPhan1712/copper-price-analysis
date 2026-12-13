---
name: verify-project
description: Kiểm chứng dự án copper-price-analysis sau khi sửa tài liệu, script, cấu trúc, dữ liệu hoặc báo cáo LaTeX. Chạy kiểm tra harness, liên kết nội bộ, test dữ liệu, SHA-256 SOURCES.csv, đối chiếu chỉ số grouped_comparison và biên dịch XeLaTeX. Dùng trước khi commit hoặc khi người dùng nói "kiểm", "verify", "chạy test".
---

# Verify project

Chạy theo thứ tự bên dưới. Dừng ở lỗi đầu tiên, sửa rồi chạy lại từ bước đó. Chỉ chạy các bước liên quan tới phần vừa thay đổi.

1. Thay đổi `AGENTS.md`, `docs/agent/`, cấu trúc thư mục, hoặc tệp chép từ repo nhóm:
   - Chạy `python tests/verify_repo.py`.
   - Phải đạt đủ 5 mục `harness`, `doc_links`, `paper_assets`, `unit_tests`, `sources` (khớp 100% SHA-256 trong `reports/SOURCES.csv`).
2. Thay đổi script phân tích hoặc số liệu ở `reports/evaluation/grouped_comparison/` hoặc `reports/evaluation/paper_checks/`:
   - Chạy `python tests/verify_repo.py --metrics`.
   - Nếu sửa `paper_checks/`, chạy thêm `python reports/evaluation/paper_checks/check_paper_claims.py` và `python reports/evaluation/paper_checks/bootstrap_windows.py` từ gốc dự án.
3. Thay đổi báo cáo LaTeX trong `paper/`:
   - Biên dịch đủ chu kỳ `xelatex` -> `bibtex` -> `xelatex` -> `xelatex` trong thư mục `paper/` (khi đổi trích dẫn hoặc cấu trúc), hoặc chạy `python tests/verify_repo.py --paper` khi chỉ sửa văn bản.
   - Xác nhận 0 lỗi biên dịch, 0 cảnh báo `Overfull \hbox`, 0 trích dẫn hoặc tham chiếu `undefined`.
   - Đối chiếu mọi số liệu mới chỉnh sửa trực tiếp với file CSV nguồn trong `reports/`.
4. Thay đổi trước khi commit tổng hợp toàn dự án:
   - Chạy `python tests/verify_repo.py --all` và kiểm tra `git status -s` cùng `git diff --stat`.

## Quy tắc báo cáo

- Nêu rõ từng bước đã chạy, kết quả thật (số lượng file/test đạt), bước nào bỏ qua và lý do.
- Không báo xong khi lệnh kiểm chứng chưa chạy hoặc còn lỗi.
- Nếu phát hiện sai lệch giữa `reports/benchmark/`, `reports/evaluation/grouped_comparison/` và bài từng thành viên, báo thẳng cho người dùng và không tự chọn số.
