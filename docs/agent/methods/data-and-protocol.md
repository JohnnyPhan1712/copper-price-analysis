# Dữ liệu và giao thức chung

## Dữ liệu
- `data/processed/dataset_9_commodities_daily.csv`: 2.710 phiên, 13/01/2016–13/11/2026, 9 hàng hóa, ghép từ 9 CSV trong `data/raw/`.
- Hai fingerprint SHA-256 (máy `9580ede1…`, Kaggle `a761a908…`) chỉ khác kiểu xuống dòng, giá trị số giống nhau (`reports/benchmark/group_benchmark_report.md` mục 1).
- Mục tiêu: giá đóng cửa Copper phiên kế tiếp (USD/lb). Cửa sổ đầu vào 22 phiên, dự báo 1 phiên.

## Bộ biến
| Mã | Biến |
|---|---|
| FS01_CU | Copper |
| FS02_PAPER_CU | Copper, WTI, Gold, Silver (bộ bài báo) |
| FS03_PAPER_EXO | WTI, Gold, Silver |
| FS04_METALS_CU | Copper, Aluminium, Tin, Silver, Gold |
| FS05_METALS_EXO | Aluminium, Tin, Silver, Gold |
| FS06_WTI_CU | Copper, Aluminium, Tin, WTI |

Tên cũ trong CSV của Khoa (`copper_only`, `paper3_with_copper`…): bảng đối chiếu ở phần bộ biến của `reports/module1_experiment_report.md`.

## Chia dữ liệu
| Tỷ lệ | Số phiên test | Test từ |
|---|---:|---|
| 80/20 | 542 | 07/10/2024 |
| 90/10 (mốc chính) | 271 | 29/10/2025 |
| 92.5/7.5 | 204 | 30/01/2026 |
| 95/5 | 136 | 07/05/2026 |

Test đều kết thúc 13/11/2026 nên bốn tập test lồng nhau, không phải bốn bằng chứng độc lập.

- Chiến lược: `expanding`, `rolling_756`, `recency_weighted`. Scaler chỉ fit trên train. Seed 41–45.
- Walk-forward của Khoa: từ mốc 80%, gập 63 phiên, train lại từ đầu mỗi gập, validation 10% cuối trước gập, 45 epoch, patience 7.
- Mục tiêu học: `direct` (học mức giá) hoặc `residual` (học thay đổi so với hôm trước rồi cộng lại).

## Đánh giá
- Naive = giá hôm qua; là mốc so sánh bắt buộc.
- MAE, RMSE, MAPE, R², DA; ý nghĩa thống kê bằng Diebold–Mariano (HAC) và Wilcoxon + Holm.
- EDA và kiểm định: `reports/eda/`, notebook `notebooks/03_eda/`. EDA chính thức dùng 1.951 phiên tới 06/12/2023, không lấn val và test (`reports/eda/00_split_leakage_audit.csv`). EDA V26 cũ (2.195 phiên, tới 12/11/2024) lấn test 80/20 (`reports/module1_experiment_report.md` mục 1.3.1); không dẫn lẫn hai bản.
