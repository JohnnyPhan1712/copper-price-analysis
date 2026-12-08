# Tiến độ

## Đang ở đâu
- Nhóm đã chạy xong 5 phương pháp. 2026-11-29: đã tổng hợp source và sắp lại tài liệu theo ECC ở thư mục này.
- **Mốc commit repo nhóm đã đọc và chép:** `430d395` (01/12/2026, Vĩ cập nhật iTransformer 5 seed). Phiên sau chỉ xem commit mới hơn.

## Việc tiếp theo
1. Báo cáo LaTeX (`paper/` — 2026-12-08): **đã hoàn thành, rà soát bằng `paper-audit` + `latex-paper-en` và xác thực tài liệu tham khảo (13 trang)** theo chuẩn IEEE 2 cột (`IEEEtran`, tiếng Việt, `xelatex` + `bibtex`) gồm 6 mục chính, 12 bảng, 9 hình chọn lọc và 21 tài liệu tham khảo (`paper/main.tex`, `paper/sections/01_intro.tex`–`06_conclusion.tex`, `paper/references.bib`, `paper/main.pdf`). Đã hoàn tất sửa kỹ thuật LaTeX (rút Abstract xuống 245 từ ≤ 250, rút 5 từ khóa IEEE, đủ 39 dấu nối `~\cite{}`, thứ tự float chuẩn 21/21, gắn `\label`/`\ref` đủ 23 phương trình, kiểm định 19 DOI/URL thật trong `.bib` và sửa 2 tên tác giả `hu2020copper`/`luo2022copper`) cùng tinh chỉnh văn phong/logic mức `moderate` theo từng mục. Kiểm tra tự động 100% số liệu khớp CSV nguồn, 0 lỗi biên dịch, 0 `Overfull \hbox`, rà trực quan đủ 13/13 trang. Chờ người dùng xác nhận commit và push GitHub.
   - 2026-12-08 (sau): sửa báo cáo theo bản phản biện `feedback_bao_cao_do_an.md` (người dùng gửi, ở Downloads): bỏ nhận định MinMax chặn [0,1]; tách "MAE thấp hơn" với "có ý nghĩa"; hạ mức khẳng định p gộp (SA/TPE, iTransformer, Holm 30.2%); "hòa" → "chưa phát hiện khác biệt"; tách công thức Residual/Hybrid, mô tả cách tạo phần dư ARIMA và dự báo một bước trong WF; Std thay "phương sai"; thêm cấu hình ADF/KPSS, SA/TPE; Bảng VI dùng một đại lượng (trung vị hiệu ghép cặp); sửa làm tròn SA-LSTM 0.08394 → 0.08393 (Bảng XI); TPE-LSTM thấp nhất ở FS06 chứ không FS01. Kiểm tra mới ở `reports/evaluation/paper_checks/` (`check_paper_claims.py`): 3 khoảng trống 19/28/66 ngày do Nickel, 83 phiên đồng bị bỏ đều trước 06/12/2023 (đoạn train), test chỉ mất 1 phiên; tỷ lệ phiên tăng ở test 52.5–54.4%. PDF thành **14 trang** (danh mục tham khảo tràn sang trang 14), chờ người dùng chọn giữ hay rút về 13. Chưa làm (cần chạy lại): dựng dữ liệu theo lịch đồng, so có/không quan sát sau khoảng trống; chưa có mã hợp đồng/sàn/giờ đóng cửa của nguồn Investing.com.
2. Góp ý của thầy (ghi âm 2026-12-01): TPE có tốt hơn SA không, vì sao Holm, hạn chế ghép 24 cấu hình; tách bảng theo từng đề xuất. Đã làm Google Docs tổng hợp cho nhóm (id `1EXtcEEUv15bxMd1mjdDRaLi10E9MENNHI2iU8s3jdbU`) và báo cáo Word + bảng/hình tách nhóm ở `reports/evaluation/grouped_comparison/`.
3. Bản nộp code (đã xong 2026-12-01): đã chép đủ nguồn chính thức, notebook V20–V26, dự đoán, HTML của Khoa, script Vĩ; 1.665 hash `SOURCES.csv` khớp, test 4/4. Vẫn bỏ: 720 `.keras`, `scalers.npz`, zip, ảnh trùng.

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
