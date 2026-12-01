# Hoàn thành slide nhóm
- Bắt đầu: 2026-11-29 · Trạng thái: ý tưởng (chờ chốt) · Hạn: [chưa có]
- Mục tiêu: hoàn thành slide thuyết trình Canva của nhóm, hiện khoảng 70–80% (theo người dùng).
- Link: https://www.canva.com/design/DAHcMiyh71M/P8weGbBzRIOHiNFeoKKCtg/edit

## Lời người dùng
"Đây là slide của nhóm tôi nha, chưa hoàn thành nhưng cũng kha khá 70-80% rồi… sau khi làm xong việc hiện tại sẽ hoàn thành slide."

## Cần chốt
- Huy được sửa slide nào, slide nào của bạn khác?
- Hạn nộp và thời lượng trình bày.
- Đọc, sửa slide qua connector Canva (id `DAHcMiyh71M`). Canva không cho biết ai đang sửa slide nào: so hai lần đọc và `updated_at` trước khi sửa, không sửa slide đang có người sửa.

## Nguồn dùng khi làm
- Số liệu: `docs/methods/`, `reports/benchmark/`. Sơ đồ: `reports/pipelines/`.
- Lời thuyết trình, ôn bảo vệ của Khoa: `reports/slides/`.
- Dàn ý 27 slide: `docs/notes/CAU_TRUC_SLIDE_THUYET_TRINH.md` (kho của người dùng, đọc khi được nhắc).
- Điểm lệch cần tránh lặp lại trên slide: mục Tồn đọng của `docs/progress.md`.

## Kết quả rà slide 2026-11-29 (26 trang, chờ người dùng quyết nội dung)
Số tính lại từ `reports/tpe_lstm/fs0*/metrics_by_run.csv`, `reports/itransformer/tables/`, `reports/hybrid_arima_gru/results_by_seed.csv`, `reports/baselines/nonsa_holdout_results.csv`. Cấu hình chung = 6 FS × 6 tổ hợp chia–cách train.
1. Không slide kết quả nào có Naive. Naive TB 0.074691 (36 cấu hình), thấp hơn mọi Residual; Residual thắng Naive: iT 2/36, Hybrid, SA, TPE 1/36. Slide 20 xếp iT nhất với 0.077976.
2. Slide 20–21 dùng 24 cấu hình của 4 FS có Copper mà không ghi; slide 18 dùng đủ 36. Với 36: iT khác có ý nghĩa với Hybrid, TPE (Holm 0.0038), SA (0.0153); với 24 trên slide chỉ SA (0.0451).
3. Slide 10: GRU, LSTM tính 4 FS ("4/4"), dòng khác 6 FS. Đủ 6 FS: GRU 0.3517→0.0776, LSTM 0.6972→0.0770. Hybrid 0.0805 phải là 0.0806. Biểu đồ ghi "seed 42" nhưng 0.0691/0.1893 là TB 5 seed walk-forward FS06. Bảng 90/10, biểu đồ 80/20.
4. Slide 26: số chỉ của LSTM/GRU Direct seed 42, 12 bối cảnh; SA-LSTM Direct 5 seed ngược lại (FS02 0.5121, FS03 0.4418); DM 17/24 và 14/24 trên slide đúng (HAC Newey–West, Holm 48 phép; số 13 trước đây của agent dùng độ trễ khác); "Giải thích" trống; nằm sau slide cảm ơn.
5. PP4 Walk-Forward LSTM không có trong slide. Không có slide kết luận. Divider IV ghi "So sánh bài báo · Chuỗi cải tiến" nhưng không có slide.
6. Slide 23 lỗi thời: "Wilcoxon 5 seed", DM-HAC "sẽ làm" trong khi đã có 679 kiểm định.
7. Chưa tìm được file nguồn: slide 4 khoảng rolling 252; slide 5 EG Cu–Al 0.227, Granger, VIF 2.38.

Số trang: đã sửa và lưu 22 slide theo vị trí thật (n/26). Chưa sửa slide 2 (còn 4/25) và 19 (còn 19/25) vì đang có người sửa; slide 1, 5 không có số. Slide 26 chuyển chỗ thì số sau nó phải dồn lại.

## Bản PDF nộp 2026-11-29 (29 trang)
Theo lời người dùng "tự làm 1 bản hoàn thành": thêm trang Walk-Forward, Wilcoxon 7×7, Kết luận; điền Giải thích Copper; sửa bảng Residual về 6 FS; thêm Naive; sửa số trang, chân trang, bìa, tài liệu tham khảo. Còn chưa có file nguồn: mục 7.
