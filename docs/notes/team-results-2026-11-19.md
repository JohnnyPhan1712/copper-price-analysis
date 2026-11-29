# Kết quả thực nghiệm của nhóm (tới 19/11)
- Loại: kiến-thức
- Ngày: 2026-11-19
- Trạng thái: còn đúng

Nguồn: repo `cooper_price_prediction_project`, commit `35b9f93` (19/11/2026). Lần sau chỉ cần xem commit mới hơn mốc này.
- Khoa: `Module1/Mythos_report_formated_V20_V21_V22.md` (bản tổng hợp V20–V22; bỏ qua bản chưa format)
- Quân: `quan task/result/rolling_expanding_summary_report.md`

## Dữ liệu (theo Khoa — dùng làm chính)
- `data/raw/commodities_9_daily.csv` ← chép từ `data/raw/dataset_9_commodities_daily.csv` (Investing.com).
- 2.710 phiên, 13/01/2016 – 13/11/2026, không ô trống. Cột: Copper, Aluminium, Nickel, Tin, Iron_Ore_62, Silver, Gold, WTI, Brent. Giá đồng đơn vị $/lb.
- Quân dùng bộ khác: 5.231 phiên 2006–2026 → số của Quân không so trực tiếp với Khoa.

## Thiết lập của Khoa
- Dự báo 1 phiên tới, cửa sổ 22 phiên. Chia theo thời gian 80/20, 90/10, 92.5/7.5, 95/5.
- Direct = dự báo thẳng giá; Residual = dự báo chênh lệch giá rồi cộng giá hôm qua; Naive = giá hôm qua.
- Chiến lược train: Expanding, Rolling 756 phiên, Recency (trọng số half-life 252).
- Mô hình: LSTM, GRU, CNN-LSTM, CNN-GRU (Direct/Residual), Ridge Residual, SimpleRNN, SA-LSTM (HP bài báo và HP tìm lại). Độ đo: MAE, RMSE (+ DA cho SA). Chưa có MAPE, R².

## Số chính (MAE, $/lb)
| Split | Tốt nhất (fitted) | MAE | Naive |
|---|---|---|---|
| 80/20 | GRU Residual, Paper3+Cu, Expanding | 0.068780 | 0.069001 |
| 90/10 | GRU Residual, Legacy14+Cu, Expanding | 0.076951 | 0.077077 |
| 92.5/7.5 | GRU Residual, WTI+Cu, Recency | 0.075028 | 0.075116 |
| 95/5 | GRU Residual, Paper3+Cu, Recency | 0.072357 | 0.072799 |

- Residual ≈ Naive (hơn < 0.6%); walk-forward 5 seed: GRU Residual 0.0451–0.0455 vs Naive 0.0451, DM-HAC không ổn định → **chưa mô hình nào thắng Naive chắc chắn**.
- Direct và SA-LSTM kém hẳn (MAE 0.18–1.2). Thay Gold/Silver bằng WTI: lúc tốt lúc xấu tuỳ mô hình.
- Quân (LSTM 2 lớp, Copper+WTI+Gold+Silver): Expanding MAE 0.117, Rolling 0.226, Naive 0.069.

**Áp dụng khi:** viết chương 4, làm t002 (phải so với Naive), chọn mô hình cho nhóm.
