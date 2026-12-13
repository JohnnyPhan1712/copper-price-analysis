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
├── data/                         # mã nguồn: 9 CSV gốc (raw/) và bản ghép (processed/)
├── notebooks/                    # mã nguồn thực nghiệm theo bước CRISP-DM (02..05)
├── reports/                      # kết quả thực nghiệm, SOURCES.csv, evaluation/
├── tests/                        # kiểm thử (test_walk_forward_lstm.py) và verify_repo.py
├── paper/                        # sản phẩm nộp: báo cáo LaTeX Springer LNCS (tiếng Việt)
├── .claude/skills/               # skill dự án (verify-project, sync-group-repo)
└── docs/
    ├── agent/                    # tài liệu agent (progress, decisions, methods, plans)
    ├── inputs/                   # tài liệu đầu vào ban đầu (base-paper, lectures, samples, templates)
    └── notes/                    # kho ghi chú cá nhân
```

Đặc tả phương pháp và giao thức: `docs/agent/methods/`.

## Luồng làm việc
Dữ liệu gốc → `02` ghép → `03` EDA và kiểm định → `04` huấn luyện từng phương pháp (Kaggle, Colab) → `05` đánh giá → `reports/benchmark` và `reports/evaluation/grouped_comparison` → `paper/` (báo cáo LaTeX).

Kiểm tra nhanh toàn dự án:
```powershell
python tests/verify_repo.py
```

Thiết lập dùng chung skill trên máy mới cho Antigravity và Codex (PowerShell, không cần quyền admin):
```powershell
New-Item -ItemType Directory -Force .agents | Out-Null
New-Item -ItemType Junction -Path .agents\skills -Target .claude\skills
```

Trọng số mô hình và bản nháp nằm ở repo nhóm.
