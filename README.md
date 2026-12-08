# Copper Price Analysis (Dự báo giá đồng)

Đồ án IS403 — Phân tích dữ liệu kinh doanh, lớp IS403.R11, nhóm 15. Dự báo giá đồng phiên kế tiếp và so sánh 5 phương pháp với mốc Naive.

## Tổng quan
- **Bài báo nền tảng**: *Copper price prediction using LSTM recurrent neural network integrated simulated annealing algorithm* (PLOS ONE, 2023), https://doi.org/10.1371/journal.pone.0285631.
- **Dữ liệu**: 2.710 phiên, 13/01/2016–13/11/2026, 9 hàng hóa (Investing.com); mục tiêu là giá đóng cửa Copper (USD/lb).
- **Đánh giá**: MAE, RMSE, MAPE, R², DA; kiểm định Diebold–Mariano và Wilcoxon.

| Mã | Phương pháp | Người làm |
|---|---|---|
| PP1 | SA-LSTM và mô hình nền (LSTM, GRU, Ridge) | Viên Đăng Khoa |
| PP2 | TPE-LSTM | Nguyễn Thành Công |
| PP3 | iTransformer | Lê Tấn Vĩ |
| PP4 | Walk-Forward LSTM | Lê Anh Quân |
| PP5 | Hybrid ARIMA–GRU | Phan Ngọc Đức Huy |

## Cấu trúc
```text
copper-price-analysis/
├── data/raw, data/processed      # 9 CSV gốc, bản ghép
├── notebooks/
│   ├── 02_data_preparation/  03_eda/
│   ├── 04_modeling/{sa_lstm,baselines,tpe_lstm,itransformer,walk_forward_lstm,hybrid_arima_gru}/
│   └── 05_evaluation/
├── reports/
│   ├── <phương pháp>/            # kết quả, cùng tên với notebook
│   ├── eda, benchmark, evaluation, pipelines
│   └── SOURCES.csv               # nguồn gốc từng file: repo nhóm, commit, SHA-256
├── paper/                        # báo cáo LaTeX (IEEE 2 cột, tiếng Việt)
├── tests/
└── docs/methods/                 # phương pháp, giao thức, kết quả
```
Phương pháp và kết quả: `docs/methods/`.

## Luồng làm việc
Dữ liệu gốc → `02` ghép → `03` EDA và kiểm định → `04` huấn luyện từng phương pháp (Kaggle, Colab) → `05` đánh giá → `reports/benchmark` & `reports/evaluation/grouped_comparison` → `paper/` (báo cáo LaTeX).

Trọng số mô hình và bản nháp nằm ở repo nhóm.
