# Copper Price Analysis & Prediction (Dự báo Giá Đồng)

Đồ án môn IS403 — Phân tích dữ liệu kinh doanh (lớp IS403.R11, nhóm 15). Dự báo giá đồng bằng các mô hình chuỗi thời gian, học máy và học sâu.

## 1. Tổng quan
- **Yêu cầu đồ án**: theo khung báo cáo của giảng viên, nội dung ở `docs/report/` (5 chương: Giới thiệu, Nghiên cứu liên quan, Phương pháp, Thực nghiệm, Kết luận).
- **Bài báo nền tảng**: *Copper price prediction using LSTM recurrent neural network integrated simulated annealing algorithm* (PLOS ONE, 2023) — bản .md ở `docs/base-paper/en/`.
- **Mô hình**: [chưa chốt]
- **Độ đo đánh giá**: MAE, RMSE, MAPE, R² (Bảng 4.1 của báo cáo).
- **Dữ liệu**: biến mục tiêu là giá đóng cửa của đồng; biến giải thích: [chưa chốt].

## 2. Cấu trúc thư mục
```text
copper-price-analysis/
├── AGENTS.md / CLAUDE.md   # quy tắc cho agent
├── data/
│   ├── raw/                # dữ liệu thô
│   └── processed/          # dữ liệu sau xử lý
├── notebooks/              # các bước phân tích, đặt tên theo naming.md — [chưa có]
├── src/                    # mã Python tái sử dụng
│   ├── data/               # tải/xử lý dữ liệu
│   ├── features/           # đặc trưng, chuẩn hóa
│   ├── models/             # định nghĩa mô hình
│   └── utils/              # độ đo, vẽ biểu đồ
└── docs/                   # tài liệu, báo cáo, task — xem docs/README.md
```
Hình dùng cho báo cáo lưu ở `docs/report/assets/`.

## 3. Pipeline
[chưa chốt — sẽ cập nhật khi chọn xong mô hình và dữ liệu]
