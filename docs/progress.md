# Tiến độ

## Đang ở đâu
- Nhóm đã chạy xong 5 phương pháp. 2026-11-29: đã tổng hợp source và sắp lại tài liệu theo ECC ở thư mục này.
- **Mốc commit repo nhóm đã đọc và chép:** `7531c52` (29/11/2026). Phiên sau chỉ xem commit mới hơn.

## Việc tiếp theo
1. Hoàn thành slide: `docs/plans/2026-11-29-complete-slides.md` (ý tưởng, chờ chốt).
2. Báo cáo: chỉ làm khi người dùng đề cập (`docs/notes/reports/`). Chương 3–5 còn khung mẫu, đề mục chưa đổi theo 5 phương pháp.

## Tồn đọng (báo nhóm, không tự sửa)
**Nên báo (ảnh hưởng slide, báo cáo):**
- Sơ đồ 03 (CNN–LSTM), 04 (CNN–GRU) không khớp phạm vi: tài liệu Khoa và notebook chính thức ghi không CNN, `reports/baselines/nonsa_holdout_results.csv` không có mô hình CNN.
- Sơ đồ 01, 02 ghi LSTM/GRU không SA chỉ chạy FS01/02/04/06, trong khi `nonsa_holdout_results.csv` có đủ 6 FS và benchmark lấy FS03 làm tốt nhất của LSTM Residual ở 90/10.
- Notebook SA chính thức (02 của Khoa) không có output; từ lúc nhóm đưa lên (25/11) đã vậy, cả lịch sử git không có bản nào có output. Số SA-LSTM dựa vào lần chạy cũ V21–V25: notebook cũ V21, V22 có output; V23, V25 không output nhưng có CSV; V24 không output, zip kết quả chỉ còn trong lịch sử git (`6cfafd3`). Notebook 04, 05 và `reports/evaluation/evaluate_module1.html` cũng không có output.

**Không ảnh hưởng số liệu (nhắc kèm nếu tiện):**
- `Pineline/README.md` của nhóm: trỏ `TPE+LSTM/final-tpe-lstm.ipynb` không tồn tại; dòng sơ đồ 8 còn ghi "DM test vs. Naive & ARIMA" dù hình ghi "DM-HAC test vs. Naive".
- Báo cáo của Vĩ ghi không xếp hạng FS06 cùng FS01–FS05 vì fingerprint, còn benchmark lại xếp. Hai fingerprint chỉ khác CRLF/LF (đổi xuống dòng `dataset_9_commodities_daily.csv` ra đúng cả hai mã), không cần chạy lại.

## Ghi chú
- Kiểm thử: `python tests/test_walk_forward_lstm.py` (4 test, chỉ kiểm cấu trúc và dữ liệu, không train).
- `docs/notes/reports/assets/` trống: hình 1.1, 3.1, 4.1 trong các chương chưa có file.
- `reports/slides/presentation_skeleton.pptx` là khung trước bản Canva.
