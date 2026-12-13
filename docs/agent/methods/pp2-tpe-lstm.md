# PP2 — TPE-LSTM so với SA-LSTM (Công)

## Cách làm
LSTM tìm siêu tham số (số unit hai lớp, learning rate) bằng TPE, đối chứng SA với ngân sách bằng nhau: 16 trial mỗi phương pháp, mục tiêu học và seed; tìm trên 80/20 expanding rồi khóa cho phần còn lại.

## Giao thức
6 FS × 6 bối cảnh (4 tỷ lệ expanding, thêm rolling và recency ở 90/10) × 2 phương pháp × 2 mục tiêu × 5 seed. Notebook không có mô hình Naive; so Naive lấy từ phương pháp khác.

## Kết quả
- 90/10 Residual, tốt nhất ở FS01: SA-LSTM 0.07745, TPE-LSTM 0.07801. Direct trung bình 6 FS: SA 0.45492, TPE 0.43748. Nguồn: `reports/benchmark/group_ablation_6_feature_sets_all_members.csv`.
- SA so với TPE, 180 cặp Residual: SA nhỉnh hơn nhẹ (p Holm 0.013); riêng mốc 80/20 và 90/10 thì hòa. Nguồn: `reports/benchmark/group_wilcoxon_signed_rank_tests.csv`.

## File
Notebook `notebooks/04_modeling/tpe_lstm/` (`04_tpe_lstm_fs01` tới `fs06`); kết quả `reports/tpe_lstm/` chia theo `fs01`…`fs06` (`metrics_by_run.csv`, `test_predictions.csv`, `paired_comparison_*.csv`, `locked_best_hyperparameters.json`, hình ở `figures/`).

## Lưu ý
Trọng số và loss từng seed (khoảng 1,6 GB) chỉ ở repo nhóm, `TPE+LSTM/`.
