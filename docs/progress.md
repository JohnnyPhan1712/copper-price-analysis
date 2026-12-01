# Tiến độ

## Đang ở đâu
- Nhóm đã chạy xong 5 phương pháp. 2026-11-29: đã tổng hợp source và sắp lại tài liệu theo ECC ở thư mục này.
- **Mốc commit repo nhóm đã đọc và chép:** `7531c52` (29/11/2026). Phiên sau chỉ xem commit mới hơn.

## Việc tiếp theo
1. Slide: đã rà và sửa 22 số trang, chờ người dùng quyết nội dung (`docs/plans/2026-11-29-complete-slides.md`).
2. Bản nộp: đã lọc, push `ef11dc0` (606 file, giữ lịch sử; 122 file bỏ theo dõi còn trên máy và xem được ở `c5531ac`). Đã chép thêm notebook V21, V22 (đã push `11e4a39`). Theo ý người dùng ("thà đủ còn hơn bỏ xót"): đã chép thêm 1.012 file từ `7531c52` (notebook V20–V26, dự đoán, loss, HTML của Khoa, script Vĩ) và viết `requirements.txt`; 1.613 hash `SOURCES.csv` khớp, test 4/4; **đã commit và push `66fc45a`** (2026-12-01, repo đang công khai); sau đó bỏ khối gitignore, đưa cả `docs/`, `AGENTS.md` lên để làm trên cloud. Vẫn bỏ: 720 `.keras`, `scalers.npz`, zip, ảnh trùng.
3. Nộp thầy: `docs/submission/Nhom15.zip` (không lên git) gồm `Nhom15_Slide.pdf` 29 trang và 31 HTML. PDF hoàn thiện trên máy bằng `docs/submission/finish_slide.py` từ bản sao Canva `DAHcTL4zODY`; bản Canva gốc của nhóm (`DAHcMiyh71M`) không có các chỉnh này.
   - 2026-12-01: theo yêu cầu của Huy đã sửa 8 chỗ chữ và ghi chú Slide 20–22 trên bản gốc `DAHcMiyh71M`, và cập nhật `docs/presentation-hybrid-arima-gru.md` (kiến thức, lời thoại, 13 câu hỏi). PDF và zip trong `docs/submission/` (29 trang) chưa có các sửa này và chưa có hai slide kết quả Hybrid (21–22).
   - 2026-12-01: script dựng ảnh Slide 21–22 và xuất PDF ôn nằm ở `reports/slides/hybrid_arima_gru/` (README trong đó); ảnh dựng lại trùng từng điểm ảnh bản đang trên Canva.
4. Báo cáo: chỉ làm khi người dùng đề cập (`docs/notes/reports/`). Chương 3–5 còn khung mẫu, đề mục chưa đổi theo 5 phương pháp.

## Tồn đọng (báo nhóm, không tự sửa)
**Nên báo (ảnh hưởng slide, báo cáo):**
- Sơ đồ 03 (CNN–LSTM), 04 (CNN–GRU) không khớp phạm vi: tài liệu Khoa và notebook chính thức ghi không CNN, `reports/baselines/nonsa_holdout_results.csv` không có mô hình CNN.
- Sơ đồ 01, 02 ghi LSTM/GRU không SA chỉ chạy FS01/02/04/06, trong khi `nonsa_holdout_results.csv` có đủ 6 FS và benchmark lấy FS03 làm tốt nhất của LSTM Residual ở 90/10.
- (Đã chốt, không hỏi Khoa nữa) Khoa xác nhận phần Khoa chỉ gồm 3 HTML (`Module1/html`): EDA, Non-SA có output; Đánh giá (notebook 04) 0/7 ô. Notebook 02, 04, 05 chưa từng có output trong git. Không cần chạy lại: số SA-LSTM 90/10 trong benchmark khớp V21, V22 (hai notebook cũ có output và có CSV). Slide và báo cáo không dẫn HTML Đánh giá; dẫn CSV trong `reports/sa_lstm/v21_h1_ablation`, `v22_wti`, `reports/baselines/`.
- V24 (12 dòng, không có dòng 90/10) chỉ còn zip trong lịch sử git (`6cfafd3`); báo cáo Khoa dùng để đủ 48/48, benchmark 90/10 không dùng.

**Không ảnh hưởng số liệu (nhắc kèm nếu tiện):**
- `Pineline/README.md` của nhóm: trỏ `TPE+LSTM/final-tpe-lstm.ipynb` không tồn tại; dòng sơ đồ 8 còn ghi "DM test vs. Naive & ARIMA" dù hình ghi "DM-HAC test vs. Naive".
- Báo cáo của Vĩ ghi không xếp hạng FS06 cùng FS01–FS05 vì fingerprint, còn benchmark lại xếp. Hai fingerprint chỉ khác CRLF/LF (đổi xuống dòng `dataset_9_commodities_daily.csv` ra đúng cả hai mã), không cần chạy lại.

## Ghi chú
- Kiểm thử: `python tests/test_walk_forward_lstm.py` (4 test, chỉ kiểm cấu trúc và dữ liệu, không train).
- `docs/notes/reports/assets/` trống: hình 1.1, 3.1, 4.1 trong các chương chưa có file.
- `reports/slides/presentation_skeleton.pptx` là khung trước bản Canva.
