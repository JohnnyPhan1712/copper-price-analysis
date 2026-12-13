# PP4 — Walk-Forward LSTM (Quân)

## Cách làm
LSTM 39→111, lr 5e-5, train lại theo cửa sổ: Expanding hoặc Rolling (W=756), mỗi S=40 phiên, `cold_start` (chọn trên validation). Đối chứng Static (train-only, train+val) và Naive.

## Giao thức
6 FS, Direct và Residual; walk-forward Residual 5 seed ở 80/20 và 90/10, các phần khác 1 seed.

## Kết quả
- 90/10 Residual 5 seed, FS01: Rolling 0.07730, Expanding 0.07732; Expanding chỉ dao động 0.00096 giữa 6 FS. Nguồn: `reports/benchmark/group_ablation_6_feature_sets_all_members.csv`.
- Wilcoxon 7×7 gộp 80/20 và 90/10: Expanding hạng 1 (4 thắng, 2 hòa, 0 thua). Nguồn: `reports/benchmark/group_benchmark_report.md` bảng 3.2A.

## File
Notebook `notebooks/04_modeling/walk_forward_lstm/`; kết quả `reports/walk_forward_lstm/{metrics,predictions,figures}/`, `reports/walk_forward_lstm/rolling_expanding_summary_report.md`; kiểm thử `tests/test_walk_forward_lstm.py`.

## Lưu ý
Chu kỳ train lại 40 phiên, khác 63 phiên của Khoa và Huy. Theo `Pineline/README.md` của nhóm, EarlyStopping theo train loss.
