# PP3 — iTransformer (Vĩ)

## Cách làm
Đảo trục (22 phiên × K biến thành K token), embedding 48, hai encoder 4 attention head, Dense cuối; Adam 3e-4, batch 64, tối đa 65 epoch, patience 9.

## Giao thức
6 FS × 4 tỷ lệ × 3 chiến lược × 2 mục tiêu × 5 seed (120 lượt mỗi FS) và 12 Naive mỗi FS. Thí nghiệm K=5 so với SA-LSTM là thí nghiệm riêng.

## Kết quả
- 90/10 Residual 5 seed: tốt nhất FS06 0.07738 ± 0.00041. Nguồn: `reports/itransformer/tables/metrics_by_seed_all_fs.csv`.
- FS01–FS05 gộp 12 cấu hình: Residual 0.075502 so với Naive 0.073498, thắng Naive 62/300 lượt; FS06 thắng 16/60. Nguồn: `reports/itransformer/experiment_report.md` (commit `430d395`).

## File
Notebook `notebooks/04_modeling/itransformer/`; kết quả `reports/itransformer/{tables,figures,k5_benchmark}/`; mô tả vào ra `reports/itransformer/input_output_architecture.md`.

## Lưu ý
- Commit `430d395` (01/12/2026) chạy lại FS02 và một phần FS04 Direct: 90/10 FS02 Residual 0.09409 thành 0.08867. `reports/benchmark/`, slide 22–24 vẫn theo số cũ.
- Dự báo từng ngày đủ 6 FS ở `reports/itransformer/tables/fs0*_full_run/raw_predictions.csv`.
- Vĩ tách FS06 vì fingerprint khác, nhưng báo cáo benchmark ghi hai fingerprint chỉ khác kiểu xuống dòng, số giống nhau.
- Output nhúng trong notebook FS06 là checkpoint cũ (80/120); kết quả cuối ở `reports/itransformer/tables/fs06_full_run/`.
- Link trong các file `.md` của Vĩ còn trỏ theo thư mục repo nhóm.
