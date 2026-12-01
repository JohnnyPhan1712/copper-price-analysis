# t002 — Phương pháp 5: Hybrid ARIMA–GRU

- Trạng thái: done
- Người làm: Huy · Hạn: 16/11 – 20/11/2026 (theo sheet kế hoạch của nhóm)
- Dữ liệu: `data/raw/commodities_9_daily.csv` (bộ của Khoa, chốt 19/11). Bản cũ dự kiến:
  https://www.kaggle.com/datasets/lancelot71000/copper-8-indicators-2006-2026
  (1 file `copper_8_indicators_2006_2026.csv`, ~800 KB, 8 biến 2006–2026, do Khoa tạo)

## Mục tiêu
Dự báo giá đồng bằng mô hình lai: ARIMA bắt phần tuyến tính, GRU học phần dư phi tuyến.
So với ARIMA đơn, GRU đơn và mô hình ngây thơ (giá mai = giá hôm nay), để nhóm chọn
phương pháp tốt nhất cho đồ án.

## Cách làm dự kiến (hybrid kiểu Zhang 2003)
1. Chia train/test theo thời gian (không xáo trộn).
2. Kiểm định ADF → quyết định lấy hiệu; chọn (p,d,q) bằng `auto_arima`; fit ARIMA trên train.
3. Phần dư = giá thật − dự báo ARIMA.
4. Train GRU dự báo phần dư (cửa sổ trượt, ví dụ 30 ngày).
5. Dự báo cuối = dự báo ARIMA + dự báo phần dư của GRU.
6. Đánh giá trên test: MAE, RMSE, MAPE, R².

Kết quả cần có: bảng 4 dòng (Naive, ARIMA, GRU, Hybrid) × 4 chỉ số, biểu đồ thực tế vs dự báo.

## Lưu ý
- Kết quả của Khoa (repo bạn, `lancelot task/result/14-11-copper_7_models/`): mô hình ngây thơ
  đang thắng mọi mô hình deep learning (MSE chuẩn hoá ~0.001 so với GRU ~0.028) → bắt buộc so với naive.
- Chưa xem nội dung CSV: cần kiểm tra cột, ngày trống, giá trị thiếu trước khi chạy ARIMA.
- Cập nhật 19/11 (xem `docs/notes/team-results-2026-11-19.md`): Khoa đã chạy GRU Residual
  (dự báo chênh lệch giá), gần giống hybrid này; MAE chỉ hơn Naive < 0.6% và walk-forward
  không thắng Naive chắc chắn → chỉ tiêu thật của t002 là vượt Naive.
- Bộ dữ liệu Kaggle 2006–2026 (Quân dùng) khác bộ của Khoa (2016–2026).

## Câu hỏi cần nhóm trả lời
1. Chỉ dùng chuỗi giá đồng, hay cho GRU thêm biến khác (nhôm, niken, thiếc… sau khi lọc tương quan)?
2. Tỷ lệ chia: 0.9 / 0.925 / 0.95 giống bài báo và Khoa?
3. Nộp ở đâu: notebook Kaggle hay repo GitHub của Khoa?
4. Dự báo 1 ngày hay nhiều ngày tới?

Đề xuất của agent cho bản đầu: chỉ giá đồng, chia giống Khoa, dự báo 1 ngày.

## Trao đổi
<!-- Ghi câu trả lời của nhóm / quyết định ở đây -->
- 19/11 (Huy): dữ liệu theo Khoa là chính → `data/raw/commodities_9_daily.csv`
  (2.710 phiên, 13/01/2016 – 13/11/2026). Khung chương 4 (ARIMA/SVR/RNN/RNN+LSTM) chỉ là
  khung để sẵn, đổi theo mô hình nhóm thật sự làm.
- 19/11 (Huy) trả lời 4 câu hỏi:
  1. Chỉ dùng chuỗi giá đồng.
  2. Chia 4 tỷ lệ giống Khoa: 80/20, 90/10, 92.5/7.5, 95/5.
  3. Notebook + kết quả để trong dự án này; Huy tự chạy trên Kaggle (TensorFlow/Keras như Khoa)
     và tự đẩy sang repo nhóm/Kaggle. Agent không đụng repo nhóm.
  4. Dự báo 1 phiên tới, cửa sổ 22 phiên (giống Khoa).

## Cách làm đã thống nhất (19/11)
- File: `notebooks/04_modeling_hybrid_arima_gru.ipynb`; đường dẫn dữ liệu để ở một ô đầu,
  chạy được cả trên Kaggle (`/kaggle/input/...`) lẫn máy (`data/raw/commodities_9_daily.csv`).
- ARIMA: ADF → `auto_arima` chỉ trên train → dự báo từng bước trên test (mỗi bước chỉ dùng
  dữ liệu tới hôm trước); phần dư lấy từ chính các dự báo đó, tránh rò rỉ.
- GRU học phần dư (cửa sổ 22), không chọn siêu tham số bằng test.
- Bảng Naive / ARIMA / GRU / Hybrid × MAE, RMSE, MAPE, R² cho 4 tỷ lệ + biểu đồ thực tế vs dự báo.
- Huy chạy xong tải kết quả (CSV, hình) về `reports/t002/`; agent tóm tắt vào ghi chú và đối chiếu
  với GRU Residual của Khoa.
- 19/11 (agent) chạy thử trên máy, chưa có GRU: Naive trùng khớp số của Khoa ở cả 4 split
  (chia dữ liệu giống nhau). `auto_arima` chọn ARIMA(0,1,0) ở 80/20 và 90/10, tức là bước ngẫu
  nhiên = Naive → ở 2 split này Hybrid thực chất là GRU học chênh lệch giá, giống GRU Residual của
  Khoa. ARIMA(2,1,2) ở 92.5/7.5 và 95/5 hơn Naive 0.8% và 0.3% MAE.
- 19/11 Huy chạy xong trên Kaggle (1 seed=42). Kết quả: `reports/t002/results.csv`, hình
  `actual_vs_pred_*.png`, notebook đã chạy `04_modeling_hybrid_arima_gru_kaggle.ipynb`.
  `predictions_*.csv` vẫn là bản chạy trên máy (chưa có GRU) — tải Output Kaggle để thay.
  MAE ($/lb), ΔMAE so với Naive:
  | Split | Naive | ARIMA | GRU | Hybrid | GRU Residual tốt nhất của Khoa |
  |---|---|---|---|---|---|
  | 80/20 | 0.069001 | 0.069001 (0%) | 0.2389 (+246%) | 0.069327 (+0.47%) | 0.068780 (−0.32%) |
  | 90/10 | 0.077077 | 0.077077 (0%) | 0.2951 (+283%) | 0.076743 (−0.43%) | 0.076951 (−0.16%) |
  | 92.5/7.5 | 0.075116 | 0.074556 (−0.75%) | 0.2431 (+224%) | 0.074512 (−0.80%) | 0.075028 (−0.12%) |
  | 95/5 | 0.072799 | 0.072576 (−0.31%) | 0.3338 (+359%) | 0.072482 (−0.44%) | 0.072357 (−0.61%) |
  - Hybrid hơn Naive ở 3/4 split nhưng chỉ < 1%; phần lớn lợi ích ở 92.5 và 95 đến từ ARIMA(2,1,2),
    GRU phần dư chỉ thêm ~0.1%. Chưa kiểm định DM → chưa nói được là hơn Naive có ý nghĩa.
  - Số của Khoa là cấu hình tốt nhất chọn sau khi xem test trong rất nhiều cấu hình; Hybrid chỉ 1 cấu hình.
  - GRU dự báo thẳng giá lệch thấp hẳn: giá test cao hơn mọi giá trong train, mạng không ngoại suy được.
  - Trên Kaggle, split 92.5/7.5 ARIMA chọn trend=n (trên máy là t) do khác phiên bản pmdarima.
- 19/11 Huy đồng ý thêm nhiều seed + kiểm định DM. Notebook đã sửa: SEEDS = 41–45 (giống Khoa),
  DM so với Naive (loss L1, L2; phương sai HAC Newey-West), có ô tự kiểm tra hàm DM.
  Output mới: `results_by_seed.csv` (mỗi mô hình × seed × split), `results.csv` (trung bình qua seed,
  độ lệch chuẩn MAE, ΔMAE vs Naive, số seed có p<0.05). Chờ Huy chạy lại trên Kaggle.
- 20/11 Huy chạy lại trên Kaggle với 5 seed (41–45) + DM. Kết quả: `reports/t002/results.csv`
  (trung bình qua seed), `results_by_seed.csv`, hình, notebook đã chạy. `predictions_*.csv` vẫn là
  bản chạy trên máy (không có GRU) — muốn có thì tải Output Kaggle.
  | Split | Naive MAE | ARIMA | GRU (tb 5 seed) | Hybrid (tb 5 seed, std) | Seed Hybrid p<0.05 (DM L1) |
  |---|---|---|---|---|---|
  | 80/20 | 0.069001 | 0% | +227% | +0.32% (0.00029) | 0/5 |
  | 90/10 | 0.077077 | 0% | +289% | −0.41% (0.00006) | 2/5 (p 0.047; 0.004) |
  | 92.5/7.5 | 0.075116 | −0.75% (p 0.25) | +352% | −0.94% (0.00010) | 0/5 (p 0.06–0.27) |
  | 95/5 | 0.072799 | −0.31% (p 0.75) | +377% | −0.44% (0.00013) | 0/5 |
  - Kết luận: Hybrid ổn định giữa các seed nhưng chỉ hơn Naive < 1% và hầu như không có ý nghĩa
    thống kê (chỉ 2/20 lần chạy p<0.05 với L1; L2 chỉ 1/20). Giống kết luận của Khoa: chưa thắng
    Naive chắc chắn. ARIMA(2,1,2) cũng không hơn Naive có ý nghĩa.
  - GRU dự báo thẳng giá kém hơn Naive có ý nghĩa ở cả 20 lần chạy (lệch thấp do giá test vượt
    khoảng giá train).

## Tài liệu tham khảo
- Zhang, G. P. (2003). Time series forecasting using a hybrid ARIMA and neural network model. *Neurocomputing*, 50, 159–175. — bài gốc của phương pháp (bắt buộc trích). Tập/trang ghi theo trí nhớ, cần đối chiếu.
- Diebold, F. X., & Mariano, R. S. (1995). Comparing predictive accuracy. *Journal of Business & Economic Statistics*, 13(3), 253–263. — kiểm định DM (Khoa cũng dùng).
- Khashei, M., & Bijari, M. (2010). A novel hybridization of artificial neural networks and ARIMA models for time series forecasting. *Applied Soft Computing*. — biến thể của hybrid Zhang.
- Huang, Y. et al. (2022). Application of a hybrid model based on ICEEMDAN, Bayesian hyperparameter optimization GRU and the ARIMA in nonferrous metal price prediction. *Cybernetics & Systems*. — ARIMA + GRU cho giá kim loại màu (có đồng).
- Kontopoulou, V. I. et al. (2023). A review of ARIMA vs. machine learning approaches for time series forecasting in data driven networks. *Future Internet*. — tổng quan: hybrid thường hơn từng thành phần.
