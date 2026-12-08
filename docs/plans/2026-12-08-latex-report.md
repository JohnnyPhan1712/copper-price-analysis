# Báo cáo LaTeX đồ án IS403 (IEEE 2 cột, tiếng Việt)
- Bắt đầu: 2026-12-08 · Trạng thái: hoàn thành & đã rà soát toàn diện 13/13 trang (chờ người dùng duyệt / quyết định push)
- Mục tiêu: Xây dựng bài báo cáo LaTeX hoàn chỉnh theo mẫu IEEE 2 cột (`IEEEtran`, tiếng Việt, biên dịch `xelatex`), dài khoảng 12–16 trang tại `paper/`, mọi con số đối chiếu 100% với CSV trong `reports/`.
- Không làm: Không chạy lại huấn luyện mô hình; không tự đọc/sửa `docs/notes/` (trừ 2 PDF mẫu đã tham khảo); không push GitHub khi chưa được yêu cầu.

## Thông số đã chốt
- Tác giả (Nhóm 15 – IS403.R11, ĐH CNTT – ĐHQG-HCM): Phan Ngọc Đức Huy (`24520695`), Lê Tấn Vĩ (`24521985`), Nguyễn Thành Công (`24520233`), Viên Đăng Khoa (`24520847`), Lê Anh Quân (`24521430`); email `<mssv>@gm.uit.edu.vn`.
- Nguồn số liệu chính: `reports/evaluation/grouped_comparison/tables/` (số iTransformer mới nhất từ commit `430d395`, thống nhất công thức từ dự báo từng ngày), kết hợp `reports/eda/` (bản chống rò rỉ 1.951 phiên), `reports/sa_lstm/`, `reports/baselines/`, `reports/tpe_lstm/`, `reports/itransformer/`, `reports/walk_forward_lstm/`, `reports/hybrid_arima_gru/`.
- Cấu trúc `paper/`: `main.tex`, `references.bib`, `sections/01_intro.tex`…`06_conclusion.tex`, `figures/` (chọn lọc ~7–8 hình từ `reports/`), xuất `paper/main.pdf`.

## Các bước
- [x] 1. Trích xuất toàn bộ số liệu xác thực từ các CSV nguồn trong `reports/` (EDA, 5 PP, 6 nhóm phân tích `grouped_comparison`, Walk-Forward) và kiểm tra kích thước/chất lượng hình chọn lọc.
- [x] 2. Dựng khung `paper/` (`IEEEtran` + `xelatex` tiếng Việt + `references.bib`), biên dịch thử để kiểm tra MiKTeX và gói tiếng Việt.
- [x] 3. Viết `01_intro.tex`, `02_related_work.tex`, `03_data_protocol.tex` (gồm bảng đặc tả 6 FS, bảng thống kê & kiểm định EDA chống rò rỉ, hình EDA).
- [x] 4. Viết `04_methodology.tex` (công thức và cấu hình code-faithful của 5 phương pháp PP1–PP5) và hoàn thiện `references.bib`.
- [x] 5. Viết `05_results_discussion.tex` (6 mục A–F tách nhóm theo góp ý thầy + Walk-Forward, bảng số & hình chọn lọc) và `06_conclusion.tex`.
- [x] 6. Biên dịch `paper/main.pdf` (13 trang), kiểm soát cảnh báo LaTeX (0 `Overfull \hbox`, 0 undefined refs), đối chiếu 206/206 mốc số liệu với CSV nguồn, và rà trực quan toàn bộ trang PDF.
- [x] 7. Rà soát toàn diện 13/13 trang (căn hàng tác giả, sửa Small Caps tiếng Việt, thiết kế lại 12 bảng & tách chú thích khỏi `tabular*`, tách công thức rơi số, đồng bộ `.` thập phân / `\,` nghìn, khớp Tóm tắt–Mục V-A, cân cột trang cuối), cập nhật `docs/progress.md`, chạy `tests/test_walk_forward_lstm.py`, kiểm `SOURCES.csv` và commit sạch.

## Rủi ro
- Tràn cột trong bố cục IEEE 2 cột: dùng `table*` (bảng rộng 2 cột) kèm `booktabs`, `tabularx` hoặc `\scriptsize`/`\footnotesize` có kiểm tra trực quan từng trang.
- Lệch số giữa bản EDA V26 cũ (2.195 phiên) và bản EDA chính thức (1.951 phiên) hoặc giữa `reports/benchmark/` cũ và `grouped_comparison/` mới: chỉ đọc từ nguồn đã chốt và ghi chú rõ cập nhật commit `430d395`.
