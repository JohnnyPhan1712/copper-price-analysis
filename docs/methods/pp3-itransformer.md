# PP3 — iTransformer (Vĩ)

## Cách làm
Đảo trục (22 phiên × K biến thành K token), embedding 48, hai encoder 4 attention head, Dense cuối; Adam 3e-4, batch 64, tối đa 65 epoch, patience 9.

## Giao thức
6 FS × 4 tỷ lệ × 3 chiến lược × 2 mục tiêu × 5 seed (120 lượt mỗi FS) và 12 Naive mỗi FS. Thí nghiệm K=5 so với SA-LSTM là thí nghiệm riêng.

## Kết quả
- 90/10 Residual 5 seed: tốt nhất FS06 0.07738 ± 0.00041. Direct trung bình 6 FS 1.46450 (kém nhất nhóm). Nguồn: `reports/benchmark/group_ablation_6_feature_sets_all_members.csv`.
- FS01–FS05 gộp 12 cấu hình: Residual 0.075400 so với Naive 0.073500, thắng Naive 68/300 lượt; FS06 thắng 16/60. Nguồn: `reports/itransformer/experiment_report.md`.

## File
Notebook `notebooks/04_modeling/itransformer/`; kết quả `reports/itransformer/{tables,figures,k5_benchmark}/`; mô tả vào ra `reports/itransformer/input_output_architecture.md`.

## Lưu ý
- Vĩ tách FS06 vì fingerprint khác, nhưng báo cáo benchmark ghi hai fingerprint chỉ khác kiểu xuống dòng, số giống nhau.
- Output nhúng trong notebook FS06 là checkpoint cũ (80/120); kết quả cuối ở `reports/itransformer/tables/fs06_full_run/`.
- Link trong các file `.md` của Vĩ còn trỏ theo thư mục repo nhóm. Script `export_fiveseed_results.py` không chép (phụ thuộc cấu trúc cũ).
