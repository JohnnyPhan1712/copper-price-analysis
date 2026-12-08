# Script siêu gọn: Hybrid ARIMA–GRU (Slide 20, 21, 22)

Người nói: Huy · Môn IS403.R11, nhóm 15 · Khoảng 3–4 phút · Khớp với bản Canva 30 trang ngày 01/12/2026

**Cách dùng:** chữ thường là lời nói. Chữ trong ngoặc vuông là việc cần làm, **không đọc**. Một xu là một phần trăm đô-la Mỹ.

---

## Slide 20. Ý tưởng của mô hình

**[Chỉ nhánh trên của sơ đồ]**

Tiếp theo, em xin trình bày mô hình lai ARIMA và GRU, theo ý tưởng của tác giả Zhang năm 2003. ARIMA dự báo trước phần quy luật đơn giản của giá đồng. Phần nó đoán lệch gọi là phần dư.

**[Chỉ nhánh dưới, rồi ô số 8]**

GRU, một mạng học sâu, nhìn hai mươi hai phiên gần nhất để đoán phần dư đó. Giá cuối cùng bằng giá ARIMA dự báo cộng với phần GRU bù thêm. Em còn cho GRU đoán thẳng mức giá để đối chứng.

**[Chỉ hộp 2 ở giữa, nói chậm lại]**

Khi huấn luyện một lần, với hai cách chia tám mươi – hai mươi và chín mươi – mười, ARIMA tự chọn cấu hình không – một – không. Số một ở giữa là lấy giá ngày sau trừ giá ngày trước một lần. Ví dụ, giá đi từ 5 đô, lên 5 đô 10, rồi 5 đô 22, 5 đô 30, 5 đô 41. Mức giá cứ trôi lên, nhưng trừ ra chỉ còn 10 xu, 12 xu, 8 xu, 11 xu, khá ổn định, gọi là chuỗi dừng. Chỉ khi trừ xong mà vẫn còn trôi thì mới phải trừ lần hai. Hai số không và việc không có xu hướng trôi cố định khiến giá ngày mai được dự báo đúng bằng giá hôm nay. Vì vậy, GRU thật ra học mức tăng giảm so với hôm qua.

---

## Slide 21. Kết quả của mô hình

**[Chỉ hai ô xanh lá ở trên]**

So với GRU đoán thẳng, mô hình lai giảm sai số trung bình khoảng 31 xu một pound khi huấn luyện một lần, và 26 xu khi cứ 63 phiên huấn luyện lại một lần. Cả hai cách đều tốt hơn ở toàn bộ 120 cặp so sánh.

**[Chỉ bảng bên dưới]**

Còn so với việc lấy luôn giá hôm qua thì sao? Em xét mười phần trăm dữ liệu cuối, gồm 271 phiên. Giá hôm qua lệch trung bình khoảng 7,71 xu. Mô hình lai chỉ dùng giá đồng lệch khoảng 7,74 xu khi huấn luyện một lần, và 7,79 xu khi huấn luyện lại định kỳ. Rất sát, nhưng chưa vượt. GRU đoán thẳng thì lệch tới 38,2 xu.

**[Chỉ cột ngoài cùng bên phải]**

Em kiểm định Diebold–Mariano để xem chênh lệch có đáng tin không. Trong 120 lượt của mỗi cách huấn luyện, gộp cả bốn cách chia dữ liệu, không lượt nào thắng giá hôm qua một cách có ý nghĩa.

---

## Slide 22. Vì sao, và đầu vào ảnh hưởng thế nào

**[Chỉ biểu đồ bên trái]**

Đường cam là GRU đoán thẳng, nằm thấp hơn giá thật vì phần lớn giá giai đoạn này cao hơn vùng giá mạng từng học. Đường xanh là mô hình lai, bám sát chủ yếu nhờ nền gần bằng giá hôm qua, chưa có nghĩa là đoán được biến động.

**[Chỉ biểu đồ cột bên phải]**

Trong sáu bộ biến đầu vào, chỉ dùng giá đồng là tốt nhất, sai số cao hơn giá hôm qua 0,48 phần trăm khi huấn luyện một lần và 1,05 phần trăm khi huấn luyện lại định kỳ. Thêm biến bên ngoài chưa giúp ích.

**[Chỉ hai ô số 2 và số 3 ở dưới]**

Huấn luyện lại định kỳ lúc tốt hơn, lúc kém hơn huấn luyện một lần, và chưa đủ bằng chứng để nói hai cách khác nhau. Về cách dùng dữ liệu, xét trung bình sáu bộ trên mười phần trăm cuối, dùng toàn bộ lịch sử cho sai số thấp nhất.

**[Chỉ thông điệp cuối slide]**

Tóm lại, mô hình lai sửa được lỗi trượt nền giá của cách đoán thẳng, chứ chưa vượt được giá hôm qua. Phần của em đến đây là hết ạ.

---
