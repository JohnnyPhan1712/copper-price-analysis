# 3. Các phương pháp đề xuất / thực nghiệm
Chương này trình bày bốn phương pháp được sử dụng. Bảng 3.1 tóm tắt đặc điểm chính của từng phương pháp.

Bảng 3.1: So sánh tổng quan các phương pháp dự báo
| Mô hình | Nhóm | Ưu điểm | Hạn chế |
|---|---|---|---|
| ARIMA | Thống kê | Đơn giản, dễ diễn giải, phù hợp chuỗi ngắn và tuyến tính | Giả định chuỗi dừng, khó nắm bắt quan hệ phi tuyến |
| SVR | Học máy | Xử lý được quan hệ phi tuyến nhờ hàm nhân, ít bị quá khớp khi dữ liệu nhỏ | Nhạy với siêu tham số, không mô hình hóa trực tiếp thứ tự thời gian |
| RNN | Học sâu | Xử lý dữ liệu tuần tự, học phụ thuộc theo thời gian | Dễ bị mất mát/bùng nổ đạo hàm với chuỗi dài |
| RNN + LSTM | Học sâu | Học được phụ thuộc dài hạn nhờ cơ chế cổng | Nhiều tham số, cần nhiều dữ liệu và thời gian huấn luyện |
<!-- Nguồn: Nhóm tổng hợp -->

## 3.1 ARIMA
ARIMA(p, d, q) là mô hình thống kê kết hợp thành phần tự hồi quy AR(p), sai phân bậc d để làm chuỗi dừng và trung bình trượt MA(q).
<!-- ADF, chọn d; p, q bằng ACF/PACF hoặc AIC/BIC; công thức; Ljung–Box; SARIMA nếu có mùa vụ -->
- Tham số: p = [ ], d = [ ], q = [ ].

## 3.2 SVR
SVR (Support Vector Regression) là mở rộng của SVM cho bài toán hồi quy, tìm hàm f(x) sao cho sai số không vượt quá ngưỡng ε đối với phần lớn quan sát, đồng thời giữ mô hình đủ phẳng.
<!-- cửa sổ trượt/lag; kernel RBF; C, ε, γ; GridSearchCV + TimeSeriesSplit; chuẩn hóa -->
- Tham số: kernel = [ ], C = [ ], ε = [ ], γ = [ ], độ dài cửa sổ = [ ].

## 3.3 RNN
Mạng nơ-ron hồi quy (RNN) xử lý dữ liệu tuần tự bằng trạng thái ẩn truyền qua từng bước thời gian: h_t = f(W_x·x_t + W_h·h_(t−1) + b).
<!-- số lớp, đơn vị ẩn, kích hoạt, loss, optimizer, epoch, batch size; vanishing gradient -->
[ ]

## 3.4 RNN + LSTM
LSTM (Long Short-Term Memory) bổ sung trạng thái ô nhớ và ba cổng (cổng quên, cổng vào, cổng ra) giúp mạng giữ hoặc loại bỏ thông tin có chọn lọc, từ đó học được phụ thuộc dài hạn.

![Hình 3.1: Kiến trúc mô hình RNN kết hợp LSTM](assets/lstm-architecture.png)
<!-- Chưa có ảnh. Nguồn: Nhóm tự vẽ -->

<!-- lớp LSTM xếp chồng, Dropout, Dense; siêu tham số; early stopping -->
[ ]
