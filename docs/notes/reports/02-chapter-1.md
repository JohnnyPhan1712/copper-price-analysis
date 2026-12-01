# 1. Giới thiệu
Chương này trình bày bài toán dự báo mà nhóm giải quyết, những khó khăn chính và hướng tiếp cận được đề xuất trong báo cáo.

## 1.1 Đầu vào, đầu ra của bài toán
<!-- Dự báo cái gì, trên dữ liệu nào, bước thời gian nào -->
- Đầu vào (Input): [ ]
- Đầu ra (Output): [ ]

Luồng tổng quan của bài toán được minh họa ở Hình 1.1.

![Hình 1.1: Sơ đồ tổng quan quy trình dự báo](assets/pipeline.png)
<!-- Chưa có ảnh: Dữ liệu thô → Tiền xử lý → Chia train/test → Huấn luyện → Đánh giá → Dự báo (draw.io). Nguồn: Nhóm tự vẽ -->

## 1.2 Thách thức
- Tính phi tuyến và nhiễu: [ ]
- Xu hướng và tính mùa vụ: [ ]
- Dữ liệu thiếu, ngoại lai hoặc ít quan sát: [ ]
- Chọn mô hình và siêu tham số phù hợp: mô hình thống kê cổ điển, học máy và học sâu có giả định và yêu cầu dữ liệu khác nhau.

## 1.3 Hướng giải quyết đề xuất
Nhóm xây dựng và so sánh bốn phương pháp dự báo đại diện cho ba hướng tiếp cận: thống kê (ARIMA), học máy (SVR) và học sâu (RNN, RNN kết hợp LSTM). Các mô hình được huấn luyện trên cùng một tập dữ liệu, cùng cách chia train/test và được đánh giá bằng cùng một bộ tiêu chí để so sánh công bằng.

[Đóng góp chính của nhóm: ]
