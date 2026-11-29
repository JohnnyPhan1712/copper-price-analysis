# 4. Thực nghiệm
Chương này trình bày bộ dữ liệu, cách thiết lập thực nghiệm, các tiêu chí đánh giá và kết quả so sánh bốn mô hình.
<!-- nguồn dữ liệu, số quan sát, khoảng thời gian, tiền xử lý, tỷ lệ train/test theo thời gian, môi trường -->
[ ]

## 4.1 Các tiêu chí đánh giá
Các mô hình được đánh giá bằng các độ đo trong Bảng 4.1, trong đó y_t là giá trị thực, ŷ_t là giá trị dự báo và n là số quan sát của tập kiểm tra.

Bảng 4.1: Các tiêu chí đánh giá mô hình dự báo
| Tiêu chí | Công thức | Ý nghĩa |
|---|---|---|
| MAE | (1/n) · Σ \|y_t − ŷ_t\| | Sai số tuyệt đối trung bình, dễ diễn giải theo đơn vị gốc |
| RMSE | √[(1/n) · Σ (y_t − ŷ_t)²] | Phạt nặng sai số lớn, cùng đơn vị với dữ liệu |
| MAPE | (100%/n) · Σ \|(y_t − ŷ_t) / y_t\| | Sai số theo phần trăm, thuận tiện so sánh giữa các chuỗi |
| R² | 1 − Σ(y_t − ŷ_t)² / Σ(y_t − ȳ)² | Mức độ mô hình giải thích được biến thiên của dữ liệu |
<!-- Nguồn: Nhóm tổng hợp -->

## 4.2 Kết quả thực nghiệm
Kết quả của các mô hình trên tập kiểm tra được tổng hợp ở Bảng 4.2 và minh họa ở Hình 4.1.

Bảng 4.2: Kết quả dự báo của các mô hình trên tập kiểm tra
| Mô hình | MAE | RMSE | MAPE (%) | R² |
|---|---|---|---|---|
| ARIMA | [ ] | [ ] | [ ] | [ ] |
| SVR | [ ] | [ ] | [ ] | [ ] |
| RNN | [ ] | [ ] | [ ] | [ ] |
| RNN + LSTM | [ ] | [ ] | [ ] | [ ] |
<!-- Nguồn: Kết quả thực nghiệm của nhóm -->

![Hình 4.1: So sánh giá trị thực và giá trị dự báo của các mô hình](assets/prediction-comparison.png)
<!-- Chưa có ảnh. Nguồn: Kết quả thực nghiệm của nhóm -->

<!-- Nhận xét: mô hình tốt nhất theo từng tiêu chí; thống kê vs học máy vs học sâu; siêu tham số; thời gian huấn luyện; chỗ dự báo sai nhiều -->
[ ]
