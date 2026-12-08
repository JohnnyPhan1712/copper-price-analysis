# Tiến độ

## Đang ở đâu
- Nhóm đã chạy xong 5 phương pháp. 2026-11-29: đã tổng hợp source và sắp lại tài liệu theo ECC ở thư mục này.
- **Mốc commit repo nhóm đã đọc và chép:** `430d395` (01/12/2026, Vĩ cập nhật iTransformer 5 seed). Phiên sau chỉ xem commit mới hơn.

## Việc tiếp theo
1. Slide: đã rà và sửa 22 số trang, chờ người dùng quyết nội dung (`docs/plans/2026-11-29-complete-slides.md`).
2. Bản nộp: đã lọc, push `ef11dc0` (606 file, giữ lịch sử; 122 file bỏ theo dõi còn trên máy và xem được ở `c5531ac`). Đã chép thêm notebook V21, V22 (đã push `11e4a39`). Theo ý người dùng ("thà đủ còn hơn bỏ xót"): đã chép thêm 1.012 file từ `7531c52` (notebook V20–V26, dự đoán, loss, HTML của Khoa, script Vĩ) và viết `requirements.txt`; 1.613 hash `SOURCES.csv` khớp, test 4/4; **đã commit và push `66fc45a`** (2026-12-01, repo đang công khai); sau đó bỏ khối gitignore, đưa cả `docs/`, `AGENTS.md` lên để làm trên cloud. Vẫn bỏ: 720 `.keras`, `scalers.npz`, zip, ảnh trùng.
3. Nộp thầy (đã xong ngày 01/12): bản sao Canva `DAHcTL4zODY` và sửa 8 chỗ chữ Slide 20–22 trên bản gốc nhóm `DAHcMiyh71M` (file zip/PDF nộp thầy cũ trong `docs/submission/` và bản ghi chú slide đã dọn khỏi repo, còn trong lịch sử git).
   - Script dựng ảnh Slide 21–22 và xuất PDF ôn nằm ở `reports/slides/hybrid_arima_gru/` (README trong đó); ảnh dựng lại trùng từng điểm ảnh bản đang trên Canva.
4. Góp ý của thầy (ghi âm 2026-12-01): TPE có tốt hơn SA không, vì sao Holm, hạn chế ghép 24 cấu hình; tách bảng theo từng đề xuất. Đã làm Google Docs tổng hợp cho nhóm (id `1EXtcEEUv15bxMd1mjdDRaLi10E9MENNHI2iU8s3jdbU`) và báo cáo Word có bảng, hình tách nhóm ở `reports/evaluation/grouped_comparison/`. Chờ nhóm: đính chính câu "4/6 hay 5/6", cập nhật slide 22–24, chốt phân công.
5. Báo cáo LaTeX (mục tiêu hiện tại — 2026-12-08): đã kiểm tra đối chiếu repo nhóm (`430d395`, 1.667/1.667 file khớp), tham khảo 2 mẫu bài báo IEEE 2 cột, tinh chỉnh quy tắc `docs/notes/` và chuẩn bị chốt phương án viết báo cáo LaTeX.

## Tồn đọng (báo nhóm, không tự sửa)
**Nên báo (ảnh hưởng slide, báo cáo):**
- `reports/benchmark/` và slide 22–24 dùng số iTransformer cũ (FS02 chạy lại ở `430d395`); Wilcoxon n = 24 đổi: SA 0.0451 thành 0.0492, Hybrid 0.1575 thành 0.1902, TPE 0.1688 thành 0.2897, kết luận không đổi.
- p Granger trên slide 5 chưa có file nguồn, không tái lập được; bảng thay thế ở `reports/evaluation/grouped_comparison/tables/g4_granger_train_only.csv`.
- Sơ đồ 03 (CNN–LSTM), 04 (CNN–GRU) không khớp phạm vi: tài liệu Khoa và notebook chính thức ghi không CNN, `reports/baselines/nonsa_holdout_results.csv` không có mô hình CNN.
- Sơ đồ 01, 02 ghi LSTM/GRU không SA chỉ chạy FS01/02/04/06, trong khi `nonsa_holdout_results.csv` có đủ 6 FS và benchmark lấy FS03 làm tốt nhất của LSTM Residual ở 90/10.
- (Đã chốt, không hỏi Khoa nữa) Khoa xác nhận phần Khoa chỉ gồm 3 HTML (`Module1/html`): EDA, Non-SA có output; Đánh giá (notebook 04) 0/7 ô. Notebook 02, 04, 05 chưa từng có output trong git. Không cần chạy lại: số SA-LSTM 90/10 trong benchmark khớp V21, V22 (hai notebook cũ có output và có CSV). Slide và báo cáo không dẫn HTML Đánh giá; dẫn CSV trong `reports/sa_lstm/v21_h1_ablation`, `v22_wti`, `reports/baselines/`.
- V24 (12 dòng, không có dòng 90/10) chỉ còn zip trong lịch sử git (`6cfafd3`); báo cáo Khoa dùng để đủ 48/48, benchmark 90/10 không dùng.

**Không ảnh hưởng số liệu (nhắc kèm nếu tiện):**
- `Pineline/README.md` của nhóm: trỏ `TPE+LSTM/final-tpe-lstm.ipynb` không tồn tại; dòng sơ đồ 8 còn ghi "DM test vs. Naive & ARIMA" dù hình ghi "DM-HAC test vs. Naive".
- Báo cáo của Vĩ ghi không xếp hạng FS06 cùng FS01–FS05 vì fingerprint, còn benchmark lại xếp. Hai fingerprint chỉ khác CRLF/LF (đổi xuống dòng `dataset_9_commodities_daily.csv` ra đúng cả hai mã), không cần chạy lại.

## Ghi chú
- Kiểm thử: `python tests/test_walk_forward_lstm.py` (4 test, chỉ kiểm cấu trúc và dữ liệu, không train).
- `reports/slides/presentation_skeleton.pptx` là khung trước bản Canva.
