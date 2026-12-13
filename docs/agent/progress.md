# Tiến độ

## Đang ở đâu
- Nhóm đã chạy xong 5 phương pháp. 2026-12-13: nâng cấp khung hỗ trợ agent sang chuẩn `pstack` / `johnny-mode` (`docs/agent/`, `docs/inputs/`, `.claude/skills/`, `tests/verify_repo.py`) và chuyển hoàn chỉnh báo cáo `paper/` sang mẫu **Springer LNCS** (28 trang, 0 lỗi, 0 `Overfull \hbox`).
- **Mốc commit repo nhóm đã đọc và chép:** `430d395` (01/12/2026, Vĩ cập nhật iTransformer 5 seed). Phiên sau chỉ xem commit mới hơn.

## Yêu cầu bắt buộc của giảng viên cho báo cáo `paper/` (phải giữ trong mọi đợt sửa)
1. **Template LaTeX bắt buộc:** dùng đúng bộ **Springer LNCS** (`llncs.cls` v2.24, `splncs04.bst`) giải nén tại `docs/inputs/templates/` (được kiểm tự động trong `tests/verify_repo.py`).
2. **Mục Phương pháp (Mục 4):** phải trình bày tóm tắt đủ 3 nội dung cho từng mô hình và phương pháp: (a) đặc điểm chính về lý thuyết, (b) kiến trúc mô hình đã xây dựng, và (c) đầy đủ thông số/tham số cài đặt khớp mã nguồn đã chạy.
3. **Góp ý học thuật (ghi âm 2026-12-01):** tách bảng theo từng đề xuất, trả lời trực diện TPE có tốt hơn SA không, vì sao dùng hiệu chỉnh Holm, và hạn chế khi gộp 24 cấu hình (bộ bảng/hình tách nhóm ở `reports/evaluation/grouped_comparison/`).

## Việc tiếp theo
1. **Báo cáo LaTeX (`paper/`):**
   - Bản hiện tại (2026-12-13): **Springer LNCS**, 28 trang, 6 mục, 15 bảng, 9 hình, 21 tài liệu tham khảo (`splncs04.bst`), đã đối chiếu toàn bộ phản biện vòng 1 (`docs/notes/feedback_bao_cao_do_an.md`), `python tests/verify_repo.py --all` đạt 7/7. Đã commit và push lên `origin/main`.
   - Đợt phản biện tiếp theo của nhóm (nếu có): đối chiếu file `.md` phản biện mới với 3 yêu cầu bắt buộc của giảng viên ở trên và 4 mục tồn đọng bên dưới để báo lại cho người dùng và nhóm (không tự bỏ yêu cầu của thầy hoặc đoán số liệu chưa chạy).
2. **Bản nộp code (đã xong 2026-12-01):** đã chép đủ nguồn chính thức, notebook V20–V26, dự đoán, HTML của Khoa, script Vĩ; 1.665 hash `reports/SOURCES.csv` khớp, test 4/4. Vẫn bỏ: 720 `.keras`, `scalers.npz`, zip, ảnh trùng.

## Tồn đọng (báo nhóm, không tự sửa)

**A. Từ phản biện báo cáo (`docs/notes/feedback_bao_cao_do_an.md` — nhắc khi làm báo cáo hoặc nhóm gửi phản biện mới):**
- **Nguồn dữ liệu Investing.com (§3.2 — cần hỏi Khoa):** thiếu mã hợp đồng/URL tải, sàn (COMEX/LME/NYMEX), quy ước chuỗi liên tục, múi giờ và giờ đóng cửa của 9 CSV gốc; chưa thể khẳng định chống rò rỉ giờ đóng cửa giữa các sàn.
- **Khoảng trống ngày (§3.1 — chỉ đổi nếu nhóm chạy lại):** chưa dựng lại dataset theo lịch Copper làm trục chính (bỏ 3 chuỗi không dùng là Nickel, Iron Ore, Brent để khôi phục 57/77 phiên mất ở 3 khoảng trống lớn) và chưa chạy đối chứng có/không 55 mẫu huấn luyện chạm 3 khoảng trống này. Báo cáo đã chứng minh **0/542 mẫu kiểm thử bị ảnh hưởng** (`reports/evaluation/paper_checks/date_gaps_impact_summary.csv`).
- **Bất cân xứng giao thức giữa các thành viên (§6.1, §7.1 — đã minh bạch trong báo cáo, chỉ đổi nếu chạy lại):** PP1 Non-SA holdout (Khoa) chạy 1 seed (seed 42) thay vì 5 seed; PP4 Walk-Forward (Quân) refit mỗi 40 phiên còn PP1/PP5 là 63 phiên; PP5 ước lượng `auto_arima` trên đoạn trước test gồm cả 10% validation ở mốc 92.5/7.5 và 95/5 (nơi chọn `ARIMA(2,1,2)`; tập test vẫn hoàn toàn ngoài mẫu).
- **Thí nghiệm mở rộng về nguyên nhân (tùy chọn, không bắt buộc cho báo cáo hiện tại):** đối chứng tách vai trò chuẩn hóa/kiến trúc/hàm kích hoạt ở Direct (§4.1); tách độ dài train trên cùng một đoạn test cố định (§7.5); ablation bỏ attention liên biến trên iTransformer (§6.1); mô phỏng giao dịch có phí và Sharpe.

**B. Lệch số liệu/tài liệu trong repo nhóm (nên báo vì ảnh hưởng slide/benchmark):**
- `reports/benchmark/` và slide 22–24 dùng số iTransformer cũ (FS02 chạy lại ở `430d395`); Wilcoxon n = 24 đổi: SA 0.0451 thành 0.0492, Hybrid 0.1575 thành 0.1902, TPE 0.1688 thành 0.2897, kết luận không đổi.
- p Granger trên slide 5 chưa có file nguồn, không tái lập được; bảng thay thế ở `reports/evaluation/grouped_comparison/tables/g4_granger_train_only.csv`.
- Sơ đồ 03 (CNN–LSTM), 04 (CNN–GRU) không khớp phạm vi: tài liệu Khoa và notebook chính thức ghi không CNN, `reports/baselines/nonsa_holdout_results.csv` không có mô hình CNN.
- Sơ đồ 01, 02 ghi LSTM/GRU không SA chỉ chạy FS01/02/04/06, trong khi `nonsa_holdout_results.csv` có đủ 6 FS và benchmark lấy FS03 làm tốt nhất của LSTM Residual ở 90/10.
- (Đã chốt, không hỏi Khoa nữa) Khoa xác nhận phần Khoa chỉ gồm 3 HTML (`Module1/html`): EDA, Non-SA có output; Đánh giá (notebook 04) 0/7 ô. Slide và báo cáo dẫn CSV trong `reports/sa_lstm/v21_h1_ablation`, `v22_wti`, `reports/baselines/`.
- V24 (12 dòng, không có dòng 90/10) chỉ còn zip trong lịch sử git (`6cfafd3`); báo cáo Khoa dùng để đủ 48/48, benchmark 90/10 không dùng.

**C. Không ảnh hưởng số liệu (nhắc kèm nếu tiện):**
- `Pineline/README.md` của nhóm: trỏ `TPE+LSTM/final-tpe-lstm.ipynb` không tồn tại; dòng sơ đồ 8 còn ghi "DM test vs. Naive & ARIMA" dù hình ghi "DM-HAC test vs. Naive".
- Báo cáo của Vĩ ghi không xếp hạng FS06 cùng FS01–FS05 vì fingerprint, còn benchmark lại xếp. Hai fingerprint chỉ khác CRLF/LF (đổi xuống dòng `dataset_9_commodities_daily.csv` ra đúng cả hai mã), không cần chạy lại.

## Ghi chú
- Kiểm chứng chuẩn dự án: `python tests/verify_repo.py` (chi tiết quy trình ở `.claude/skills/verify-project/SKILL.md`).
- Kiểm thử riêng Walk-Forward LSTM: `python tests/test_walk_forward_lstm.py` (4 test cấu trúc và dữ liệu, không train).
