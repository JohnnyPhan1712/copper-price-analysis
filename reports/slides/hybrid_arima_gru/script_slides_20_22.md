# Script thuyết trình: Hybrid ARIMA–GRU (Slide 20, 21, 22)

Người nói: Huy · Môn IS403.R11, nhóm 15 · Khớp với bản Canva 30 trang ngày 01/12/2026

**Cách dùng:** chữ thường là lời nói, đọc được nguyên văn. Chữ trong ngoặc vuông là việc cần làm hoặc số đang hiện trên slide, **không đọc**. Một xu là một phần trăm đô-la Mỹ, nên 0,07745 trên slide đọc là "khoảng 7,74 xu".

---

## Slide 20. Ý tưởng của mô hình

**[Nhìn cả lớp, chưa chỉ slide]**

Ở phần trước, nhóm đã so hai cách đặt bài toán: đoán thẳng mức giá, và đoán mức thay đổi so với hôm qua. Tiếp theo, em xin trình bày mô hình lai ARIMA và GRU, theo ý tưởng của tác giả Zhang năm 2003.

Ý tưởng là chia việc cho hai mô hình. ARIMA là mô hình thống kê, lo phần quy luật tuyến tính, tức phần đơn giản của giá đồng. Phần mà ARIMA chưa giải thích được gọi là phần dư. Phần dư đó được giao cho GRU, một mạng học sâu, học tiếp.

**[Chỉ nhánh trên của sơ đồ, ô số 2]**

Nhánh phía trên chỉ dùng giá đồng. Thay vì tự chọn cấu hình ARIMA bằng tay, em dùng công cụ Auto-ARIMA. Công cụ này kiểm tra xem chuỗi giá cần lấy hiệu mấy lần, sau đó thử nhiều cấu hình và chọn cấu hình cân bằng tốt nhất giữa độ khớp và độ đơn giản. Toàn bộ việc chọn chỉ dùng dữ liệu trước giai đoạn kiểm tra, nên không bị nhìn trước đáp án. Lấy giá thật trừ đi giá ARIMA dự báo, em được phần dư.

**[Chỉ nhánh dưới, từ ô số 3 đến ô số 5]**

Ở nhánh phía dưới, mỗi lần chạy em chọn một trong sáu bộ biến đầu vào. Dữ liệu được chuẩn hóa theo riêng phần huấn luyện, rồi lấy hai mươi hai phiên gần nhất, khoảng một tháng giao dịch, đưa vào mạng GRU. GRU đọc dữ liệu theo thứ tự thời gian, giống LSTM nhưng gọn hơn: hai cổng thay vì ba cổng. Mạng có hai tầng, sáu mươi tư nút rồi ba mươi hai nút, sau đó qua các lớp Dense để cho ra một con số. Cấu hình này theo khung GRU chung của nhóm, cố định từ đầu, không chỉnh theo kết quả kiểm tra.

**[Chỉ ô số 8, rồi hộp 1 ở góc dưới trái]**

Cuối cùng, em lấy giá ARIMA dự báo, cộng với phần bù mà GRU dự báo, để ra giá cuối cùng. Trong sơ đồ còn một nhánh GRU đoán thẳng mức giá, dùng để đối chứng.

**[Chỉ hộp 2 ở giữa, nói chậm lại]**

Điểm đáng chú ý nhất nằm ở đây. Khi huấn luyện một lần, với hai cách chia dữ liệu là tám mươi – hai mươi và chín mươi – mười, Auto-ARIMA đều chọn cùng một cấu hình rất đơn giản, là ARIMA không – một – không.

Số một ở giữa là số lần lấy giá ngày sau trừ giá ngày trước. Ví dụ, giá đi từ 5 đô, lên 5 đô 10, rồi 5 đô 22, 5 đô 30, 5 đô 41. Nhìn vào mức giá thì thấy nó cứ trôi lên. Nhưng nếu lấy mỗi ngày trừ ngày trước đó, chỉ còn 10 xu, 12 xu, 8 xu, 11 xu, tức là dao động khá ổn định. Chuỗi ổn định như vậy gọi là chuỗi dừng, và điều này phù hợp với kiểm định tính dừng ở phần khảo sát dữ liệu. Với giá đồng, trừ một lần là đủ; chỉ khi trừ xong mà vẫn còn trôi thì mới phải trừ lần hai.

Hai số không ở hai bên nghĩa là mức tăng giảm của ngày mai không đoán được theo kiểu tuyến tính từ những ngày trước. Cấu hình được chọn cũng không có xu hướng trôi cố định, nên mức thay đổi được dự báo bằng không. Vì vậy, giá ngày mai được dự báo đúng bằng giá hôm nay. Đây chính là mốc Naive của nhóm.

Khi đó, phần dư giao cho GRU cũng chính là mức tăng giảm so với hôm qua. Nói cách khác, mô hình lai quay về đúng ý tưởng Residual của nhóm: lấy giá hôm qua làm nền, rồi chỉ học phần thay đổi.

**[Chỉ hộp 3 ở góc dưới phải]**

Một điểm cần nói rõ. ARIMA luôn chạy trên giá đồng, nên sáu bộ biến chỉ làm thay đổi đầu vào của GRU. Bộ nào có giá đồng thì cột giá đồng được thay bằng phần dư. Riêng bộ số ba và bộ số năm không đưa giá đồng vào GRU, nhưng bước cộng cuối cùng vẫn dùng nền ARIMA. Vì vậy hai bộ này không phải là bỏ hoàn toàn lịch sử giá đồng.

Sau đây là kết quả của mô hình.

---

## Slide 21. Kết quả so với GRU đoán thẳng và so với giá hôm qua

**[Mở đầu]**

Em đánh giá mô hình theo hai câu hỏi. Thứ nhất, nó có tốt hơn để GRU đoán thẳng mức giá không? Thứ hai, nó có tốt hơn việc lấy luôn giá hôm qua không?

**[Chỉ hai ô xanh lá ở trên: −0,307 và −0,263]**

Với câu hỏi thứ nhất, em so mô hình lai và GRU đoán thẳng theo từng cặp, cùng bộ biến, cùng cách chia dữ liệu, cùng lần chạy. Sáu bộ biến, bốn cách chia, năm lần chạy, tổng cộng là 120 cặp.

Ô bên trái là cách huấn luyện một lần rồi dùng luôn cho cả giai đoạn kiểm tra, gọi là Holdout. Ở cách này, mỗi phiên mô hình lai đoán lệch ít hơn GRU đoán thẳng trung bình khoảng 31 xu trên một pound đồng.

Ô bên phải là cách cứ 63 phiên lại huấn luyện lại một lần, gọi là Walk-Forward. Ở cách này, mức lệch giảm khoảng 26 xu. Và trong cả hai cách, mô hình lai đều lệch ít hơn ở toàn bộ 120 cặp.

**[Chỉ bảng bên dưới]**

Với câu hỏi thứ hai, em xét mốc chính của nhóm: dùng chín mươi phần trăm dữ liệu đầu để xây dựng mô hình, và mười phần trăm cuối để kiểm tra. Phần kiểm tra gồm 271 phiên, từ cuối tháng 10 năm 2025 đến giữa tháng 11 năm 2026.

**[Chỉ dòng vàng: 0,07708 và 0,9579]**

Dòng đầu là Naive, tức cứ lấy giá hôm qua làm dự báo. Chỉ làm vậy thôi, mỗi phiên đã lệch trung bình chỉ khoảng 7,71 xu. Hệ số R bình phương, tức độ bám sát, đã là 0,9579 trên thang tối đa là 1. Cho nên nếu chỉ thấy R bình phương cao, chưa thể nói là mô hình giỏi.

**[Chỉ hai dòng xanh nhạt: 0,07745 và 0,07789]**

Hai dòng xanh nhạt là mô hình lai khi đầu vào chỉ có giá đồng, tức bộ biến số một. Huấn luyện một lần thì lệch khoảng 7,74 xu; huấn luyện lại định kỳ thì lệch khoảng 7,79 xu. Hai con số này rất sát giá hôm qua, nhưng vẫn cao hơn một chút.

**[Chỉ hai dòng trắng: 0,08058 và 0,08268]**

Nếu lấy trung bình cả sáu bộ biến, mức lệch là khoảng 8,06 xu khi huấn luyện một lần và 8,27 xu khi huấn luyện lại định kỳ.

**[Chỉ dòng đỏ: 0,38196]**

Trong khi đó, GRU đoán thẳng mức giá, huấn luyện một lần, lệch trung bình khoảng 38,2 xu, gần gấp năm lần giá hôm qua.

**[Chỉ cột ngoài cùng bên phải]**

Để biết chênh lệch này là thật hay chỉ do may rủi, em dùng kiểm định Diebold–Mariano. Kiểm định này so sai số từng ngày với giá hôm qua, và có tính đến việc sai số những ngày gần nhau liên quan với nhau. Chữ W là số lượt thắng có ý nghĩa, chữ L là số lượt thua có ý nghĩa. Nhìn cột này, không dòng nào có lượt thắng.

Gộp cả bốn cách chia dữ liệu thì mỗi cách huấn luyện có 120 lượt. Không lượt nào thắng giá hôm qua một cách có ý nghĩa. Huấn luyện một lần thua có ý nghĩa 55 lượt, huấn luyện lại định kỳ thua 93 lượt. Số còn lại là chưa đủ bằng chứng để nói khác nhau. Bốn giai đoạn kiểm tra này lồng vào nhau, nên em chỉ xem đây là xu hướng, không phải bốn bằng chứng độc lập.

**[Chỉ cột DA]**

Về đoán hướng tăng hay giảm, các dòng của mô hình lai đúng khoảng 48 đến 50 phần trăm số phiên, gần như tung đồng xu. Vậy mô hình chưa cho thấy khả năng đoán hướng.

**[Chỉ thông điệp cuối slide]**

Tóm lại, mô hình lai giảm mạnh sai số so với đoán thẳng mức giá, nhưng chưa vượt được giá hôm qua.

---

## Slide 22. Vì sao, và dữ liệu đầu vào ảnh hưởng thế nào

**[Chỉ biểu đồ bên trái]**

Slide này cho thấy rõ hơn nguyên nhân. Biểu đồ bên trái là giai đoạn kiểm tra 271 phiên vừa rồi, với đầu vào chỉ có giá đồng và huấn luyện một lần. Đường đen là giá thật, đường xanh là mô hình lai, đường cam là GRU đoán thẳng.

Đường cam nằm thấp hơn giá thật gần như suốt giai đoạn. Lý do là phần lớn giá trong giai đoạn này cao hơn vùng giá mà mạng từng được học, nên mạng khó đoán vượt ra ngoài vùng đó. Mô hình lai thì có sẵn nền giá từ ARIMA, nên không bị trượt xuống như vậy. Tuy nhiên, đường xanh bám sát chủ yếu là nhờ nền gần bằng giá hôm qua. Nhìn bám sát chưa có nghĩa là đoán được biến động.

**[Chỉ biểu đồ cột bên phải]**

Biểu đồ bên phải so sáu bộ biến với giá hôm qua. Cột càng thấp càng tốt. Cột xanh đậm là huấn luyện một lần, cột vàng là huấn luyện lại định kỳ.

Tốt nhất là bộ số một, chỉ dùng giá đồng. Sai số của nó chỉ cao hơn giá hôm qua 0,48 phần trăm khi huấn luyện một lần, và 1,05 phần trăm khi huấn luyện lại định kỳ. Đứng thứ hai là bộ số sáu, gồm đồng, nhôm, thiếc và dầu WTI, cao hơn 1,77 và 3,65 phần trăm. Kém nhất là bộ số ba, chỉ đưa dầu WTI, vàng và bạc vào GRU, cao hơn 8,13 và 19,59 phần trăm.

Cần nói rõ là phần dư của ARIMA giống hệt nhau ở cả sáu bộ. Cái thay đổi là khả năng GRU đoán phần dư đó. Trong thiết kế này, thêm biến bên ngoài chưa giúp ích. Một khả năng là mạng học phải những quan hệ không còn đúng ở giai đoạn sau, nhưng em chưa thử riêng nguyên nhân này.

**[Chỉ ô số 2 ở dưới]**

Tiếp theo là so hai cách huấn luyện. Nếu kiểm tra trên đoạn dài, là hai mươi phần trăm dữ liệu cuối, gồm 542 phiên, thì huấn luyện lại định kỳ tốt hơn: sai số trung bình sáu bộ cao hơn giá hôm qua 5,98 phần trăm, so với 9,79 phần trăm của huấn luyện một lần. Nhưng trên đoạn ngắn hơn, là mười phần trăm cuối, thì ngược lại: huấn luyện lại định kỳ cao hơn 7,26 phần trăm, còn huấn luyện một lần chỉ 4,55 phần trăm. Vậy huấn luyện lại thường xuyên hơn không phải lúc nào cũng tốt hơn. Kiểm định Wilcoxon trên từng đoạn cũng chưa đủ bằng chứng để nói hai cách khác nhau.

**[Chỉ ô số 3 ở dưới]**

Cuối cùng là cách dùng dữ liệu, vẫn ở mốc chín mươi – mười và lấy trung bình sáu bộ. Dùng toàn bộ lịch sử, gọi là Expanding, cho mức thấp nhất: cao hơn giá hôm qua 4,55 phần trăm. Ưu tiên dữ liệu gần, gọi là Recency, là 6,18 phần trăm. Huấn luyện lại định kỳ là 7,26 phần trăm. Còn chỉ học khoảng ba năm gần giai đoạn kiểm tra, gọi là Rolling, thì lên tới 32,45 phần trăm. Con số này bị kéo lên mạnh bởi bộ số ba, cao hơn tới 101,22 phần trăm, trong đó hai trên năm lần chạy bị lệch rất nhiều. Expanding và Recency chưa khác nhau có ý nghĩa, còn cả hai đều tốt hơn Rolling có ý nghĩa.

**[Chỉ thông điệp cuối slide]**

Tóm lại, với mô hình lai ở mốc chín mươi – mười, đầu vào chỉ có giá đồng cho sai số thấp nhất trong sáu bộ, và dùng toàn bộ lịch sử cho mức trung bình tốt nhất. Giá trị chính của cách làm này là sửa được lỗi trượt nền giá của cách đoán thẳng, chứ chưa phải vượt được giá hôm qua.

Phần của em đến đây là hết. Tiếp theo là phần tổng hợp và kết luận của cả nhóm ạ.

---

## Nếu cần nói nhanh, hoặc lỡ quên (khoảng 1 phút)

Mô hình lai của em để ARIMA lo phần tuyến tính, GRU học phần còn lại. Khi huấn luyện một lần ở mốc tám mươi – hai mươi và chín mươi – mười, ARIMA tự chọn đúng bằng giá hôm qua, nên mô hình lai quay về ý tưởng Residual của nhóm.

So với GRU đoán thẳng, sai số giảm trung bình khoảng 31 xu một pound khi huấn luyện một lần và 26 xu khi huấn luyện lại định kỳ, tốt hơn ở cả 120 cặp. So với giá hôm qua, ở mốc chín mươi – mười, mô hình lai tốt nhất lệch 7,74 xu, còn giá hôm qua lệch 7,71 xu. Rất sát, nhưng chưa vượt. Đầu vào chỉ có giá đồng là tốt nhất, và thêm biến bên ngoài chưa giúp ích.

---

## Chữ trên slide thì nói thành gì

| Trên slide | Nói miệng |
|---|---|
| Naive | giá hôm qua |
| Holdout | huấn luyện một lần |
| Walk-Forward 63, WF-63 | huấn luyện lại định kỳ, cứ 63 phiên một lần |
| 90/10 | chín mươi – mười, tức kiểm tra trên mười phần trăm cuối, 271 phiên |
| 80/20 | tám mươi – hai mươi, tức kiểm tra trên hai mươi phần trăm cuối, 542 phiên |
| GRU Direct | GRU đoán thẳng mức giá |
| FS01 | bộ số một, chỉ giá đồng |
| FS02 | bộ số hai: đồng, dầu WTI, vàng, bạc |
| FS03 | bộ số ba: dầu WTI, vàng, bạc |
| FS04 | bộ số bốn: đồng, nhôm, thiếc, bạc, vàng |
| FS05 | bộ số năm: nhôm, thiếc, bạc, vàng |
| FS06 | bộ số sáu: đồng, nhôm, thiếc, dầu WTI |
| TB 6 FS | trung bình sáu bộ biến |
| MAE 0,07745 | mỗi phiên lệch trung bình khoảng 7,74 xu một pound |
| ΔMAE −0,307 | lệch ít hơn khoảng 31 xu một pound |
| R² | R bình phương, tức độ bám sát |
| DA | tỷ lệ đoán đúng hướng tăng giảm |
| DM-HAC | kiểm định Diebold–Mariano |
| 0W / 2L | không thắng, hai lượt thua có ý nghĩa |
| seed | lần chạy |
| ARIMA(0,1,0) | ARIMA không – một – không |
