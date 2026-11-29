# PP5 — Hybrid ARIMA–GRU (Huy)

## Cách làm
1. `auto_arima` fit trên Copper trước test; dự báo ARIMA từng phiên.
2. Phần dư = giá thật − ARIMA. GRU 64→32, Dense 16, Dense 1 học phần dư (cửa sổ 22 phiên); FS có Copper thì thay cột Copper bằng phần dư.
3. Dự báo = ARIMA + phần dư GRU (kiểu Zhang 2003). Đối chứng: Naive, ARIMA thuần, GRU Direct.

Adam 1e-3, batch 64, 65 epoch, patience 9 (walk-forward: 45 epoch, patience 7); validation 10% cuối trước test.

## Giao thức
Holdout 6 FS × 4 tỷ lệ expanding (thêm rolling, recency ở 90/10) và walk-forward 63 phiên (9 gập), seed 41–45. DM L1 và L2 so với Naive.

## Kết quả (`reports/hybrid_arima_gru/results.csv`)
- FS01 90/10: holdout MAE 0.07745 (+0.48% so với Naive), walk-forward 0.07789 (+1.05%).
- Walk-forward: 0/120 lượt Hybrid thắng Naive có ý nghĩa, 93/120 thua (L1). FS01 tốt nhất; thêm biến ngoại sinh làm kém đi. Chi tiết: `reports/hybrid_arima_gru/hybrid_arima_gru_summary_report.md`.
- ARIMA chọn (0,1,0) ở 80/20, 90/10 và gập 1–5 của walk-forward, tức trùng Naive. Nhóm đã đổi sơ đồ và slide thành "DM test vs. Naive", không ghi "& ARIMA".
- GRU Direct thua Naive ở mọi lần chạy.

## File
Notebook `notebooks/04_modeling/hybrid_arima_gru/04_hybrid_arima_gru.ipynb` (có output, chỉ sửa 2 đường dẫn cục bộ so với `huy task/`); kết quả `reports/hybrid_arima_gru/`; sơ đồ `reports/pipelines/08_hybrid_arima_gru.png`.

## Quyết định
| Ngày | Quyết định | Lý do |
|---|---|---|
| 2026-11-22 | ARIMA đơn biến, GRU học phần dư (không làm Naive + GRU học ΔCopper) | Trùng GRU Residual của Khoa |
| 2026-11-22 | FS03, FS05: ARIMA vẫn trên Copper, GRU chỉ nhận biến ngoại sinh; ghi rõ "không hoàn toàn bỏ lịch sử Copper" | Giống cách Công, Vĩ |
| 2026-11-22 | Kiến trúc, scaler, validation theo Khoa; cấu hình cố định trước, báo đủ 6 FS | Để nhóm gộp được, không chọn theo test |
| 2026-11-27 | Thêm walk-forward đúng giao thức Khoa | Bạn trong nhóm góp ý bản holdout chưa phải walk-forward |

Trao đổi đầy đủ: `docs/notes/archived/tasks/t003-hybrid-six-feature-sets.md` (đọc khi được nhắc).
