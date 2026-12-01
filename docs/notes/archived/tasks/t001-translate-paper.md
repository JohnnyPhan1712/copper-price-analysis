# t001 — Dịch bài báo sang LaTeX tiếng Việt + so sánh kết quả
Trạng thái: done · Người làm: Phan Ngọc Đức Huy · Hạn: 15/11/2026

## Đã hiểu
- Dịch sát bài Chen et al. 2023 (`docs/base-paper/en/journal.pone.0285631.md`), không tóm tắt; viết LaTeX, bố cục giống bài gốc.
- Giữ số hiệu bảng/hình/công thức; thuật ngữ giữ tiếng Anh trong ngoặc lần đầu; hình lấy từ `docs/base-paper/en/figures/`.
- Thêm mục so sánh kết quả bài báo (MSE 0.00195 / 0.0019 / 0.00097) với kết quả chạy lại `paper_sa_lstm` trong repo của bạn (`lancelot task/result/14-11-copper_7_models/experiment_results.csv`, chỉ đọc).

- Đầu ra chỉ là bản LaTeX (+ PDF) đúng; không cập nhật vào Word IS403.
- Vị trí: `docs/base-paper/vi/` (`main.tex` + `figures/` chép từ `docs/base-paper/en/figures/`).
- Biên dịch bằng MiKTeX (XeLaTeX) trên máy; agent tự biên dịch và sửa lỗi.
- Danh mục 37 tài liệu tham khảo giữ nguyên tiếng Anh.

## Kết quả
- `docs/base-paper/vi/main.tex` + `main.pdf` (16 trang), biên dịch: `xelatex main.tex` hai lần trong `docs/base-paper/vi/`.
- 20/11 Huy yêu cầu bản dịch chỉ gồm bài báo → đã bỏ mục 6 "So sánh với kết quả chạy lại". Bản có mục 6 (19 trang, kèm `figures/rerun/`) lưu ở `docs/archived/base-paper-vi-rerun-comparison/`. Nội dung mục 6: paper_sa_lstm MSE 0,051 / 0,044 / 0,035 so với bài 0,00195 / 0,0019 / 0,00097 (lớn hơn 23–36 lần); naive persistence tốt nhất (≈0,001).
- 20/11 Huy yêu cầu bỏ 4 chú thích cuối trang (agent viết, không phải Huy) về lỗi bản gốc: ký hiệu W_o, dấu âm Eq 10, tiêu đề Bảng 2, loss 0,000569/0,00569. Đã bỏ. Sau đó Huy chọn dịch đúng nguyên văn PDF gốc ở cả 3 chỗ, kể cả lỗi in (đã đối chiếu PDF): "$o_t$ là ma trận trọng số của cổng ra", "$b_o$ … cổng vào", Eq 10 không có dấu âm, tiêu đề Bảng 2 là "Đồ thị loss…". Bản .md tiếng Anh thì giữ chỗ đã sửa, có chú thích HTML ghi bản gốc in thế nào. Bản có chú thích: `docs/archived/base-paper-vi-rerun-comparison/`.
