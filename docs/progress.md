# Tiến độ

## Đang ở đâu
- Nhóm đã chạy xong 5 phương pháp. 2026-11-29: đã tổng hợp source và sắp lại tài liệu theo ECC ở thư mục này.
- **Mốc commit repo nhóm đã đọc và chép:** `7531c52` (29/11/2026). Phiên sau chỉ xem commit mới hơn.

## Việc tiếp theo
1. Hoàn thành slide: `docs/plans/2026-11-29-complete-slides.md` (ý tưởng, chờ chốt).
2. Báo cáo: chương 3–5 còn khung mẫu, đề mục chưa đổi theo 5 phương pháp; chưa có kế hoạch.

## Tồn đọng (báo nhóm, không tự sửa)
- `Pineline/README.md` của nhóm: trỏ `TPE+LSTM/final-tpe-lstm.ipynb` không tồn tại; dòng sơ đồ 8 còn ghi "DM test vs. Naive & ARIMA" dù hình đã sửa.
- Sơ đồ 03 (CNN–LSTM), 04 (CNN–GRU) không khớp phạm vi: tài liệu Khoa nói không gồm biến thể CNN, bảng `reports/baselines/nonsa_holdout_results.csv` không có mô hình CNN.
- Notebook chính thức 02, 04, 05 của Khoa không có output; số SA-LSTM dựa vào lần chạy cũ V21–V25.
- iTransformer tách FS06 vì fingerprint, trong khi báo cáo benchmark ghi hai bản dữ liệu giống nhau về số.

## Ghi chú
- Kiểm thử: `python tests/test_walk_forward_lstm.py` (4 test, chỉ kiểm cấu trúc và dữ liệu, không train).
- `docs/report/assets/` trống: hình 1.1, 3.1, 4.1 trong các chương chưa có file.
- `reports/slides/presentation_skeleton.pptx` là khung trước bản Canva.
