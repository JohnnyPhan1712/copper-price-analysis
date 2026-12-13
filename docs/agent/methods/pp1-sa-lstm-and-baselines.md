# PP1 — SA-LSTM và mô hình nền (Khoa)

## Cách làm
- Nhánh SA: Baseline LSTM, SimpleRNN, Paper SA-LSTM (39→111, lr 5e-5, tái hiện bài báo), Reoptimized SA-LSTM (tìm lại bằng Simulated Annealing). Chỉ học Direct.
- Nhánh không SA: LSTM, GRU (Direct và Residual), Ridge Residual.
- Phạm vi chính thức: 9 mô hình được huấn luyện, không gồm biến thể CNN (`reports/module1_experiment_report.md`).

## Giao thức
Không SA: holdout seed 42, 5 mô hình × 6 FS × 4 tỷ lệ × 3 chiến lược = 360 dòng (`reports/baselines/nonsa_holdout_results.csv`). Walk-forward 63 phiên, 5 seed, chỉ FS06 ở 80/20.

## Kết quả
- 90/10 Residual: GRU 0.07695 (FS04), LSTM 0.07697 (FS03), Ridge 0.07731 (FS01). Direct tốt nhất: Paper SA-LSTM 0.18463 (FS06). Nguồn: `reports/benchmark/group_ablation_6_feature_sets_all_members.csv`.
- Walk-forward 80/20 FS06: GRU Residual 0.06910, LSTM Residual 0.06918. Nguồn: `reports/benchmark/group_benchmark_report.md` mục 2.4.

## File
| Phần | Ở đâu |
|---|---|
| Notebook | `notebooks/04_modeling/{sa_lstm,baselines}/`, `notebooks/05_evaluation/` |
| Không SA, chính thức | `reports/baselines/nonsa_*.csv` (giải nén từ `03_nonsa_artifacts.zip` của nhóm) |
| SA | `reports/sa_lstm/v21_h1_ablation`, `v22_wti`, `v23_gapfill`, `v25_fairness` |
| Không SA, lần chạy cũ | `reports/baselines/v20_full_protocol`, `v22_wti` |
| Báo cáo | `reports/module1_experiment_report.md` |

## Lưu ý
- Notebook 02 (SA), 04 và 05 chính thức không có output; số SA-LSTM lấy từ các lần chạy V21–V25. Notebook V21, V22 có output nằm ở `notebooks/04_modeling/sa_lstm/`; MAE 90/10 Expanding trong output khớp `results_h1_ablation.csv` (20/20 và 5/5 dòng).
- V21: ô huấn luyện lưu output của lần chạy lại bị ngắt (`KeyboardInterrupt` sau 1/100 job); bảng kết quả bên dưới là của lần chạy đủ trước đó. V22 chạy đủ 30/30 job.
- Phần lớn số PP1 ở 90/10 chỉ có 1 seed; so với PP khác (5 seed) phải ghi rõ.
