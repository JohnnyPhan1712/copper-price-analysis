# Tài liệu ôn và ngữ cảnh: Hybrid ARIMA–GRU (Slide 20–22)

Cập nhật 01/12/2026. Mở được bằng điện thoại để ôn. Cũng có thể dán hoặc đính kèm vào chat để AI có đủ ngữ cảnh. Lời nói nằm ở file riêng `1-script-thuyet-trinh-slide-20-22`.

## 0. Ngữ cảnh cho chat (đọc trước)

### 0.1. Dự án
- Đồ án môn Phân tích dữ liệu kinh doanh, lớp IS403.R11, nhóm 15, giảng viên Dương Phi Long (UIT). Đề tài: dự báo giá đồng phiên kế tiếp.
- Người dùng là **Huy**, làm **PP5 Hybrid ARIMA–GRU**, thuyết trình **Slide 20, 21, 22** trong deck 30 trang. Chưa rành môn nên cần giải thích ngắn bằng lời thường.
- Bốn bạn còn lại: Khoa (PP1), Công (PP2), Vĩ (PP3), Quân (PP4).
- Slide nhóm (Canva): https://www.canva.com/design/DAHcMiyh71M/P8weGbBzRIOHiNFeoKKCtg/edit

### 0.2. Tình trạng hiện tại
- Đã tính lại 600 lượt chạy từ file dự báo từng phiên; số trên Slide 20–22 khớp CSV.
- 01/12/2026: đã sửa 8 chỗ diễn giải sai trên Slide 20–22, sau đó thay Slide 21–22 bằng bản gọn. Đường dẫn nguồn chuyển vào ghi chú người nói.
- Repo GitHub đang công khai; commit mới nhất xem bằng `git log -1`.
- Bản nộp (PDF 29 trang) làm ngày 29/11/2026, không có các sửa này và không có hai slide kết quả Hybrid (21–22).

### 0.3. Cách làm việc khi nhờ AI
- Viết tiếng Việt, lời thường. Lời thuyết trình phải là văn nói tự nhiên, **không đọc ký hiệu toán**, không đọc số trần kiểu "0,07745 ở Holdout".
- Giữ đủ ví dụ, nhất là ví dụ về `d` (5,00 → 5,10 → 5,22 → 5,30 → 5,41). Chỉ rút ngắn khi được bảo.
- Mọi con số phải dẫn được về file nguồn trong `reports/`. Không có thì ghi `[chưa có]`, không đoán.
- **Không được nói** mô hình vượt Naive, hơn bài báo gốc, hay "hòa" theo nghĩa ngang nhau. Nói "chưa đủ bằng chứng khác nhau".
- Không sửa Canva hay file khi chưa được yêu cầu.

### 0.4. Năm câu phải thuộc
1. Hybrid giảm mạnh sai số so với GRU đoán thẳng: MAE thấp hơn 0,307 (Holdout) và 0,263 (WF-63) USD/lb, tốt hơn ở 120/120 cặp mỗi cách.
2. Nhưng chưa vượt Naive: 0/120 lượt thắng có ý nghĩa ở mỗi cách; thua 55 và 93 lượt.
3. Ở Holdout 80/20 và 90/10, ARIMA tự chọn (0,1,0) không hằng số, trùng giá hôm qua. Vì vậy Hybrid quay về ý tưởng Residual.
4. FS01 (chỉ giá đồng) có MAE thấp nhất trong 6 bộ ở 90/10 (0,07745 và 0,07789; Naive 0,07708). Cộng GRU chưa làm tốt hơn ARIMA thuần.
5. Expanding có trung bình 6 bộ thấp nhất (+4,55%); Rolling 756 kém nhất (+32,45%).

---

## 1. Bức tranh toàn cảnh cả đồ án (hiểu khung chung để không bị khớp nếu thầy hỏi rộng)

### 1.1. Cả nhóm đang làm bài toán gì?
- **Mục tiêu:** Nhìn **22 phiên giao dịch đã xảy ra gần nhất** (từ phiên t−22 đến phiên t−1, xấp xỉ 1 tháng giao dịch) để dự đoán **giá đóng cửa của đồng (Copper, đơn vị USD/lb) ở phiên giao dịch tiếp theo** (phiên t). Đây gọi là **dự báo một bước trước** (*one-step-ahead forecasting*), không dùng thông tin của chính ngày cần dự báo.
- **Dữ liệu dùng chung:** `data/processed/dataset_9_commodities_daily.csv` gồm **2.710 phiên giao dịch** (từ `13/01/2016` đến `13/11/2026`), lấy từ Investing.com, gồm 9 mặt hàng (Copper, Aluminium, Nickel, Tin, Iron Ore 62%, Silver, Gold, WTI, Brent).
- **Điểm xuất phát (bài báo gốc):** Bài báo của **Chen và cộng sự (2023)** đăng trên *PLOS ONE* dùng mô hình **SA-LSTM** (mạng LSTM kết hợp thuật toán Luyện kim mô phỏng *Simulated Annealing* để tìm siêu tham số) với 3 biến đầu vào là dầu WTI, Vàng, Bạc trên dữ liệu cũ giai đoạn `1990–2009`.
  - *Lưu ý bắt buộc nhớ:* Nhóm tái lập ý tưởng phương pháp trên dữ liệu mới `2016–2026`, **không** đem con số sai số MSE trên thang chuẩn hóa của bài báo gốc ra so trực tiếp với MAE (USD/lb) của nhóm, vì khác dữ liệu, khác giai đoạn và khác đơn vị đo.

### 1.2. Ba câu hỏi mở rộng của cả nhóm
Từ bài báo gốc, nhóm đặt ra 3 hướng mở rộng lớn:
1. **Dữ liệu đầu vào (6 bộ đặc trưng `FS01–FS06`):** Nếu đưa thêm chính lịch sử giá đồng và 2 kim loại đồng hành (Nhôm, Thiếc) vào thì dự báo có chính xác hơn không?
   - `FS01`: chỉ Copper
   - `FS02`: Copper, WTI, Gold, Silver *(bộ bài báo + thêm Copper)*
   - `FS03`: WTI, Gold, Silver *(đúng 3 biến ngoại sinh của bài báo, không có Copper)*
   - `FS04`: Copper, Aluminium, Tin, Silver, Gold *(kim loại mở rộng + Copper)*
   - `FS05`: Aluminium, Tin, Silver, Gold *(kim loại mở rộng, không có Copper)*
   - `FS06`: Copper, Aluminium, Tin, WTI *(kim loại + năng lượng)*
2. **Cách đặt mục tiêu học (`Direct` so với `Residual`):** Nên bắt mô hình học đoán thẳng mức giá đồng (*Direct*) hay học đoán **mức tăng/giảm so với phiên hôm qua** rồi cộng lại (*Residual*)?
3. **Mở rộng 5 phương pháp của 5 thành viên (`PP1–PP5`):**

| Mã | Thành viên | Phương pháp | Nói bằng lời thường là làm gì? | Kết quả nổi bật ở mốc chính 90/10 (nhánh Residual, MAE USD/lb) |
|---|---|---|---|---|
| **PP1** | Khoa | Dữ liệu, EDA, tái lập SA-LSTM & mô hình nền không SA (`LSTM`, `GRU`, `Ridge`) | Làm nền dữ liệu sạch, kiểm định EDA dẫn sang Residual, chạy mô hình chuẩn không dùng SA làm đối chứng cho cả nhóm | `GRU Residual` `0,07695` (FS04), `LSTM Residual` `0,07697` (FS03), `Ridge` `0,07731` (FS01) *(1 seed 42)* |
| **PP2** | Công | **TPE-LSTM** đối chứng **SA-LSTM** | Thay cách dò siêu tham số (số nút 2 tầng LSTM và tốc độ học) từ Luyện kim mô phỏng (SA) sang mô hình xác suất TPE với cùng ngân sách 16 lượt thử | `SA-LSTM` `0,07745` (FS01), `TPE-LSTM` `0,07801` (FS01) *(TB 5 seed)*; trên 180 cặp Residual, SA nhỉnh nhẹ (`p Holm = 0,013`) |
| **PP3** | Vĩ | **iTransformer** | Kiến trúc Transformer đảo trục: coi chuỗi lịch sử của mỗi mặt hàng là 1 token riêng, rồi cho chúng “chú ý” (attention) lẫn nhau | Tốt nhất ở `FS06`: `0,07738` *(TB 5 seed)*; đứng **hạng 2** Wilcoxon 7×7 (`2W / 4T / 0L`), nhưng nhánh Direct kém nhất nhóm (`1,46450`) |
| **PP4** | Quân | **Walk-Forward LSTM** | Dùng cấu trúc LSTM bài báo (`39 → 111`) nhưng không train một lần cố định mà cứ đi qua **40 phiên** lại train lại từ đầu (`cold_start`) | `WF Rolling` `0,07730`, `WF Expanding` `0,07732` (FS01, TB 5 seed); dao động giữa 6 FS cực thấp (`0,00096`); **hạng 1** Wilcoxon 7×7 (`4W / 2T / 0L`) |
| **PP5** | **Huy** | **Hybrid ARIMA–GRU** | Mô hình lai theo Zhang (2003): dùng thống kê **ARIMA** bắt phần xu hướng tuyến tính trước, rồi để mạng **GRU** học phần sai số còn dư lại; chạy đủ cả **Holdout** lẫn **Walk-Forward 63 phiên** | `Holdout` `0,07745` (FS01, TB 6 FS `0,08058`); `WF-63` `0,07789` (FS01, TB 6 FS `0,08268`) *(TB 5 seed)*; hạng `6–7` Wilcoxon 7×7 (`0W / 3T / 3L`; `T` = chưa đủ bằng chứng khác nhau; hạng chỉ có trong báo cáo benchmark, Slide 26–27 không ghi) |

### 1.3. Ba kết luận lớn nhất & Ba giới hạn cần nhớ của cả đồ án
- **Kết luận 1 — Đổi cách đặt mục tiêu sang Residual quan trọng hơn chọn kiến trúc:** Mọi phương pháp đều tốt hơn vượt trội khi chuyển từ đoán thẳng mức giá (*Direct*: MAE trung bình `0,291–1,465 USD/lb`) sang học phần thay đổi (*Residual*: `0,077–0,084 USD/lb`), thắng `43/43` cặp kiểm định DM ở mốc 90/10 (`p = 0,0000`).
- **Kết luận 2 — Chưa vượt qua được mốc Naive (lấy giá hôm qua):** Ở mốc chính 90/10, lấy đúng giá hôm qua đã có MAE `0,07708 USD/lb`. Cả nhóm Residual bám rất sát mốc này (thấp nhất là `0,07695`), nên **tuyệt đối không tuyên bố mô hình đánh bại được thị trường hay vượt Naive có ý nghĩa thống kê**.
- **Kết luận 3 — Dữ liệu đầu vào gọn (`FS01`) thường tốt hơn nhồi thêm nhiều biến:** Trong kiểm định Wilcoxon toàn nhóm, `FS01` (chỉ giá đồng) cho sai số thấp hơn có ý nghĩa so với `FS02–FS05`; với `FS06` thì chưa đủ bằng chứng khác nhau.
- **3 giới hạn phải nói thẳng nếu bị hỏi:** (1) Bốn tập kiểm tra (`80/20`, `90/10`, `92,5/7,5`, `95/5`) cùng kết thúc ngày `13/11/2026` nên **lồng vào nhau**, không phải 4 thí nghiệm độc lập; (2) Số lần chạy (seed) và chu kỳ huấn luyện lại chưa đồng đều giữa các thành viên (PP1 nhiều chỗ 1 seed, PP4 train lại mỗi 40 phiên còn PP1 và PP5 mỗi 63 phiên); (3) Dữ liệu mới có giá đóng cửa theo ngày, chưa xét giờ công bố chênh lệch múi giờ giữa các sàn và chưa có biến vĩ mô (như chỉ số USD, lãi suất, tồn kho).

---

## 2. Từ điển kiến thức nền bằng lời thường (đọc để hiểu tận gốc)

### 2.1. Tính dừng là gì? Tham số `d` trong ARIMA là gì? (Kèm ví dụ trực quan)

Nói thật đơn giản thì **`d` là “số lần lấy ngày sau trừ ngày trước”** để biến một chuỗi giá **cứ trôi lên/xuống theo xu hướng** thành một chuỗi **dao động ổn định quanh một mức cố định** (gọi là *chuỗi dừng*).

#### Hình dung bằng ví dụ giá đồng 5 ngày liên tiếp
Giả sử giá đồng 5 ngày liên tiếp là:
`5,00  →  5,10  →  5,22  →  5,30  →  5,41`

1. **Khi chưa trừ (`d = 0`, giữ nguyên mức giá gốc):**
   - Ngày đầu giá tầm `5,0`, mấy ngày sau lên `5,4`, mấy tháng sau lên `6,8`.
   - Mặt bằng giá **không đứng yên** mà cứ trôi dần lên (trung bình cứ tăng mãi) → mô hình thống kê (ARIMA) rất khó tìm một quy luật cố định trên con số gốc này. Chuỗi như vậy gọi là **chuỗi không dừng**.

2. **Khi trừ 1 lần (`d = 1`, lấy giá hôm nay trừ giá hôm qua — gọi là sai phân bậc 1):**
   - `5,10 − 5,00 = +0,10`
   - `5,22 − 5,10 = +0,12`
   - `5,30 − 5,22 = +0,08`
   - `5,41 − 5,30 = +0,11`
   - Lúc này các con số (`+0,10`, `+0,12`, `+0,08`, `+0,11`) **không bị trôi lên 6 hay 7 nữa**, mà chỉ dao động ổn định quanh một mức nhỏ (hoặc dao động quanh `0` khi giá lúc tăng lúc giảm).
   - **Lấy hiệu 1 lần như vậy là chuỗi đã ổn định (dừng) → đó chính là `d = 1`.**

3. **Vậy `d = 2` thì sao?**
   - Chỉ dùng khi trừ 1 lần xong mà chuỗi *vẫn* còn trôi theo xu hướng (ví dụ giá tăng ngày càng nhanh kiểu gia tốc), thì mới phải lấy **hiệu của hiệu** (trừ thêm lần thứ 2).
   - Với giá tài chính và giá đồng, hầu hết chỉ cần **`d = 1`** là đủ dừng rồi. Trong phần EDA của nhóm (trên 1.951 phiên đầu tới `06/12/2023`, không chạm tập test):
     - Trên **mức giá gốc**: kiểm định ADF cho `p = 0,432` (lớn hơn `0,05`) và KPSS cho `p ≤ 0,01` → dấu hiệu **không dừng**.
     - Trên **sai phân bậc 1** (trừ 1 lần): kiểm định ADF cho `p < 0,001` và KPSS cho `p ≥ 0,10` → ủng hộ chuỗi **đã dừng**.

> **Một câu gọn gàng để nhớ & nói nếu bị hỏi:**  
> *“Dạ, `d` là số lần lấy sai phân — tức lấy giá ngày hôm nay trừ ngày hôm qua — để khử xu hướng trôi của giá đồng và đưa chuỗi về trạng thái dừng. Với dữ liệu giá đồng của nhóm, chỉ cần trừ một lần (`d = 1`) là chuỗi đã dừng rồi ạ.”*

> **Bẫy hay gặp:** ví dụ trên tăng đều mỗi ngày, sao `ARIMA(0,1,0)` lại dự báo mức thay đổi bằng 0? Vì ví dụ chỉ để minh họa `d`. Nếu giá thật cứ tăng đều như vậy thì mô hình cần thêm một **hằng số trôi**. Trên dữ liệu thật ở Holdout 80/20 và 90/10, Auto-ARIMA chọn cấu hình **không có hằng số** (`trend=n`).

---

### 2.2. ARIMA `(p, d, q)`, Auto-ARIMA là gì? Ghép lại để hiểu trọn `ARIMA(0, 1, 0)`

**ARIMA** là một mô hình thống kê cổ điển rất nổi tiếng cho chuỗi thời gian, chuyên bắt **các quy luật tuyến tính** (hiểu nôm na là quy luật cộng trừ nhân chia thẳng hàng từ quá khứ). Nó gồm 3 tham số `(p, d, q)`:

- **`p` (AR — Tự hồi quy, AutoRegressive):** Hôm nay phụ thuộc vào **giá trị của mấy ngày trước đó**.
  - Ví dụ `p = 2` nghĩa là dùng giá trị của hôm qua và hôm kia để đoán hôm nay.
  - **`p = 0`** nghĩa là giá trị mấy ngày trước không giúp đoán tuyến tính được cho hôm nay.
- **`d` (I — Sai phân, Integrated):** **Số lần lấy ngày sau trừ ngày trước** để khử xu hướng và làm chuỗi dừng (như ví dụ ở mục 2.1).
  - **`d = 1`** nghĩa là chuyển sang nhìn **mức tăng/giảm giữa hai ngày liên tiếp**.
- **`q` (MA — Trung bình trượt, Moving Average):** Hôm nay phụ thuộc vào **sai số đoán hụt của mấy ngày trước đó**.
  - Ví dụ `q = 2` nghĩa là xem 2 ngày trước mô hình đoán hụt bao nhiêu để điều chỉnh cho hôm nay.
  - **`q = 0`** nghĩa là sai số mấy ngày trước không giúp đoán được cho hôm nay.

**Vậy `Auto-ARIMA` là gì?**
- Nếu làm thủ công, mình phải tự nhìn biểu đồ tự tương quan rồi đoán mò thử từng bộ `(p, d, q)` xem bộ nào hợp dữ liệu nhất — vừa dễ cảm tính vừa dễ vô tình nhìn vào tập kiểm tra.
- **`Auto-ARIMA`** (thư viện `pmdarima`) là công cụ tự động thử nhiều bộ `(p, d, q)` **chỉ trên dữ liệu trước tập kiểm tra**: **`d` được chọn bằng kiểm định tính dừng ADF**, sau đó **`p`, `q` được dò từng bước theo AIC**. AIC là điểm cân giữa “khớp tốt” và “đơn giản”: thêm tham số mà khớp không hơn bao nhiêu thì bị phạt. Nhờ vậy tránh chọn mò và không nhìn vào tập kiểm tra.

**Ghép lại để hiểu trọn vẹn `ARIMA(0, 1, 0)` trên Slide 20:**
- Trong `(p, d, q) = (0, 1, 0)`:
  - **`d = 1`:** bảo mô hình chuyển sang nhìn **mức tăng/giảm giữa hai ngày** (`giá hôm nay − giá hôm qua`).
  - **`p = 0` và `q = 0`:** sau khi trừ xong, mức tăng/giảm ngày mai **không đoán được theo cách tuyến tính từ những ngày trước**. Cấu hình được chọn cũng **không có hằng số trôi** (`trend=n`), nên dự báo cho phần chênh lệch đó là **`0`** (không đoán tăng cũng không đoán giảm).
  - Chuyển ngược lại thành giá đồng: **giá ngày mai = giá hôm nay + 0 = đúng bằng giá hôm nay** — tức là **trùng hoàn toàn với mốc Naive**!
- Trong thực nghiệm của bạn (`reports/hybrid_arima_gru/hybrid_arima_gru_summary_report.md` mục 3):
  - Ở **Holdout** `80/20`, `90/10` và 5 gập đầu của `Walk-Forward 63`, Auto-ARIMA chọn **`ARIMA(0, 1, 0)`** không hằng số.
  - Ở Holdout `92,5/7,5` và `95/5`, Auto-ARIMA chọn **`ARIMA(2, 1, 2)`**. Từ gập 6 (`30/12/2025`) của Walk-Forward, bậc đổi lần lượt thành `(1,1,0)`, `(2,1,2)`, `(1,1,4)`, `(2,1,2)`, có hằng số trôi. Khi kiểm định DM so với Naive thì **chưa đủ bằng chứng khác Naive** (`p = 0,25` ở 92,5/7,5; `p = 0,75` ở 95/5; `p = 0,71–0,98` ở Walk-Forward).
  - Vì vậy câu “ARIMA trùng Naive” ở 90/10 **chỉ đúng với Holdout**. Trong 271 phiên cuối của Walk-Forward, ARIMA trùng Naive ở 44 phiên (gập 5), còn 227 phiên dùng bậc khác.

---

### 2.3. Mạng GRU là gì? Khác gì LSTM và tại sao dùng cấu hình hiện tại?

- **GRU (*Gated Recurrent Unit*) là gì?** Là một mạng nơ-ron học sâu chuyên đọc **dữ liệu theo trình tự thời gian** (như chuỗi giá 22 ngày liên tiếp), giỏi học các **mối quan hệ phi tuyến** (biến động gãy khúc, phức tạp mà phương trình đường thẳng như ARIMA không nắm bắt được).
- **GRU hoạt động nôm na ra sao?** Khi đọc lần lượt từ ngày thứ 1 đến ngày thứ 22 trong cửa sổ đầu vào, GRU duy trì một “bộ nhớ ngắn hạn” (trạng thái ẩn) và dùng **2 cái cổng**:
  - **Cổng quên/đặt lại (*Reset gate*):** quyết định nên bỏ bớt bao nhiêu thông tin cũ khi xuất hiện thông tin mới.
  - **Cổng cập nhật (*Update gate*):** quyết định giữ bao nhiêu phần trí nhớ cũ và pha thêm bao nhiêu phần thông tin mới.
- **Khác gì LSTM?** LSTM có **3 cổng** (Forget, Input, Output) và **2 luồng bộ nhớ** (`h` và `c`), nên nhiều tham số hơn. GRU gộp lại còn **2 cổng** và **1 luồng bộ nhớ** (`h`), cấu trúc gọn hơn, ít tham số hơn (ví dụ ở tầng đầu 64 nút với **bất kỳ bộ 4 biến nào**: GRU có `13.440` tham số so với LSTM `17.664` tham số), đỡ nặng khi phải chạy lặp tới 900 lần huấn luyện (360 lần Holdout + 540 lần Walk-Forward, gồm cả Hybrid và Direct).
- **Cấu trúc mạng GRU cụ thể trong bài của bạn (ô 5 trên Slide 20):**
  - **Đầu vào:** cửa sổ `22` phiên × `F` biến (tùy bộ `FS01–FS06`).
  - **Tầng GRU 1 (`64` nút, trả toàn bộ chuỗi 22 bước)** → **Dropout `0,2`** *(tắt ngẫu nhiên 20% nút khi học để đỡ học vẹt)*.
  - **Tầng GRU 2 (`32` nút, lấy trạng thái cuối)** → **Dropout `0,2`**.
  - **Dense `16` (hàm kích hoạt ReLU)** → **Dense `1` (tuyến tính)** để xuất ra 1 con số dự đoán phần dư.
  - **Cách huấn luyện:** Hàm mất mát **MSE** (trên thang đã chuẩn hóa), bộ tối ưu **Adam** tốc độ học `0,001`, kích thước lô (*batch size*) `64`, không xáo trộn thứ tự thời gian, có **EarlyStopping** tự dừng sớm và khôi phục bộ trọng số tốt nhất trên tập validation (`65` epoch / kiên nhẫn `9` cho Holdout; `45` epoch / kiên nhẫn `7` cho Walk-Forward).
- **Lấy cấu hình này ở đâu ra?** Kế thừa **đúng khung nền Non-SA GRU của Khoa (Module 1)** và cố định trước từ đầu (không dò chọn theo tập test) để đồng bộ giao thức, ghép công bằng vào bảng so sánh của cả nhóm.

---

### 2.4. Direct vs. Residual — Tại sao mạng đoán trực tiếp (Direct) hay bị tụt nền giá?

- **Đoán trực tiếp (`Direct`):** Bắt mạng nhìn 22 ngày trước rồi trả lời câu hỏi *“ngày mai giá đồng là bao nhiêu đô?”*.
  - *Vấn đề trên bộ dữ liệu nhóm:* Trong tập huấn luyện (mốc 90/10), giá đồng cao nhất chỉ khoảng **`5,11 USD/lb`**. Nhưng bước sang tập kiểm tra (`29/10/2025 – 13/11/2026`), giá đồng tăng vọt lên gần **`6,9 USD/lb`**.
  - Khi giá thực tế vượt hẳn ra ngoài vùng giá mạng từng học, mạng đoán thẳng mức giá rất khó ngoại suy chuẩn xác → đường dự báo **bị trượt thấp hẳn xuống phía dưới giá thật** (nhìn thấy ngay đường màu cam ở biểu đồ Slide 22!). *Lưu ý:* dữ liệu được chuẩn hóa MinMax về `[0, 1]` theo tập huấn luyện, nhưng bản thân MinMax **không gây lỗi**, nó chỉ đổi thang đo; cái khó là phải đoán ngoài vùng đã học.
- **Học phần thay đổi (`Residual`) và Mô hình lai (`Hybrid ARIMA–GRU`):**
  - Thay vì bắt mạng tự đoán lại toàn bộ mặt bằng 5 đô hay 6 đô, ta **neo sẵn vào một mức nền** (với Residual là giá hôm qua; với Hybrid là mức giá ARIMA dự báo sơ bộ), rồi chỉ nhờ mạng nơ-ron đoán **phần chênh lệch nho nhỏ quanh mức nền đó** (thường chỉ vài xu mỗi ngày, dao động quanh 0, dù giá đồng đang ở mốc 4 đô hay 7 đô thì mức biến động ngày vẫn nằm gọn trong dải quen thuộc).
  - Sau đó cộng phần chênh lệch mạng đoán vào mức nền → không bị trượt nền giá nữa!

---

### 2.5. Các baseline (mô hình đối chứng) trong bài của bạn

Có hai cách hiểu chữ “baseline” khi bị thầy hỏi — bạn nắm rõ cả hai:
1. **Ba mô hình đối chứng để so thắng/thua trong notebook của bạn (`04_hybrid_arima_gru.ipynb`):**
   - **Naive:** lấy đúng giá đóng cửa hôm qua làm dự báo cho hôm nay. Đây là **mốc chuẩn bắt buộc của cả nhóm**; toàn bộ cột `ΔMAE vs Naive` và kiểm định `DM-HAC` đều lấy Naive làm chuẩn.
   - **ARIMA thuần:** chạy riêng Auto-ARIMA trên giá đồng mà **không** cộng mạng GRU, để kiểm xem gắn thêm GRU có tốt hơn để ARIMA chạy một mình không. Kết quả ở Holdout 90/10: ARIMA `0,07708`, Hybrid FS01 `0,07745`, tức **cộng thêm GRU chưa làm tốt hơn ARIMA**; phần lợi lớn so với Direct chủ yếu đến từ việc đặt lại bài toán quanh một mức nền. Bài chưa chạy kiểm định DM trực tiếp giữa Hybrid và ARIMA ở các mốc khác.
   - **GRU Direct:** chạy đúng kiến trúc mạng GRU đó nhưng dự báo thẳng mức giá đồng (không tách ARIMA), để chứng minh tách phần dư bằng ARIMA giúp sửa lỗi trượt giá mạnh cỡ nào.
2. **Khung nền kế thừa từ trong nhóm:** kiến trúc GRU, cách chia validation 10%, cách chuẩn hóa MinMax và giao thức Walk-Forward 63 phiên đều bám theo **nhánh nền Non-SA GRU của Khoa (Module 1)** — không phải kiến trúc `SA-LSTM (39 → 111)` của bài báo Chen et al. (2023).

---

### 2.6. Bốn mốc chia, Bốn chiến lược dữ liệu & Chống rò rỉ dữ liệu

#### Bốn mốc chia thời gian (tất cả đều kết thúc ngày `13/11/2026`)
| Mốc chia | Số phiên kiểm tra (test) | Ngày bắt đầu tập kiểm tra | Ghi chú |
|---|---:|---|---|
| `80/20` | 542 phiên | 07/10/2024 | Đoạn kiểm tra dài nhất (~2 năm), có lực kiểm định thống kê mạnh hơn |
| **`90/10`** | **271 phiên** | **29/10/2025** | **Mốc chính cả nhóm dùng để so sánh (~1 năm)** |
| `92,5/7,5` | 204 phiên | 30/01/2026 | Tái lập các mốc tỷ lệ của bài báo gốc |
| `95/5` | 136 phiên | 07/05/2026 | Đoạn kiểm tra ngắn nhất (~nửa năm) |

> **Tại sao gọi là “tập test lồng nhau”?** Vì đoạn 136 phiên của `95/5` nằm lọt bên trong đoạn 204 phiên của `92,5/7,5`, đoạn đó lại nằm lọt trong 271 phiên của `90/10`, và tất cả nằm trong 542 phiên của `80/20`. Do dùng chung dữ liệu giai đoạn cuối nên **không được coi là 4 thí nghiệm độc lập**.

#### Bốn chiến lược huấn luyện (chạy đủ ở mốc 90/10)
- **Holdout Expanding:** Dùng toàn bộ lịch sử từ đầu (`13/01/2016`) tới trước ngày test; `10%` cuối của đoạn này để làm validation, GRU **train 1 lần duy nhất** rồi giữ nguyên trọng số để dự báo cả tập test. *(Ở 90/10, GRU chỉ được học tới `12/11/2024`; gần một năm sau đó là validation.)*
- **Holdout Rolling 756:** Chỉ lấy **756 phiên (~3 năm) ngay trước đoạn validation**, train 1 lần duy nhất. *(Mục đích thử xem bỏ dữ liệu quá cũ có giúp mô hình bám thị trường mới hơn không.)*
- **Holdout Recency-Weighted:** Vẫn dùng toàn bộ lịch sử từ đầu như Expanding, nhưng **gán trọng số cao hơn cho dữ liệu mới** (chu kỳ bán rã `252` phiên ≈ 1 năm: mẫu cách mẫu huấn luyện mới nhất 252 phiên có trọng số bằng một nửa), train 1 lần duy nhất.
- **Walk-Forward 63 (`walk_forward_63`):** Bắt đầu từ mốc `80%` (542 phiên test), chia thành **9 gập** (8 gập × 63 phiên + gập cuối 38 phiên). Cứ đi hết 1 gập **63 phiên (~1 quý giao dịch)**, mô hình mở rộng thêm dữ liệu mới vừa đi qua rồi **chọn lại bậc ARIMA, fit lại scaler và train lại GRU từ đầu**. Ba dòng trên khác nhau về **dữ liệu**; WF-63 khác về **giao thức**. Cột “WF-63 ở 90/10” là 271 phiên cuối của chuỗi 542 phiên này. Từ gập 6, WF dùng **nhiều dữ liệu hơn** Holdout 90/10.

#### Ba lớp chống rò rỉ dữ liệu (*Data Leakage*)
1. **`Auto-ARIMA`** chỉ được nhìn dữ liệu giá đồng **trước điểm bắt đầu tập kiểm tra** (hoặc trước từng gập với Walk-Forward) để chọn bậc và ước lượng tham số; dự báo ngày t chỉ dùng dữ liệu tới t−1 (trong notebook có ô code tự kiểm tra rò rỉ).
2. **Bộ chuẩn hóa MinMaxScaler** (tách riêng 1 bộ cho đầu vào X và 1 bộ cho mục tiêu phần dư/giá) **chỉ fit trên phần train trước tập validation**; validation và test chỉ áp dụng biến đổi theo thang đó.
3. **Tập validation** luôn là `10%` cuối của phần trước tập test (giữ đúng thứ tự thời gian, không chia ngẫu nhiên, không xáo trộn); **tập test chỉ dùng chấm điểm cuối cùng**, không dùng để chọn siêu tham số hay chọn cấu hình. *(Nếu bị hỏi sâu: ARIMA được khớp cả trên đoạn validation, nên validation không hoàn toàn độc lập với ARIMA; tập test thì không bị dùng.)*

---

### 2.7. Giải thích toàn bộ các chỉ số đánh giá (Metrics) & Kiểm định thống kê

#### 5 chỉ số đo độ chính xác (tính trên giá gốc `USD/lb` sau khi đảo chuẩn hóa)
1. **MAE (*Sai số tuyệt đối trung bình*, đơn vị `USD/lb`):** Trung bình mỗi ngày mô hình đoán lệch bao nhiêu đô/pound so với giá thật. **Chỉ số chính của cả nhóm** — càng thấp càng tốt. *(Kèm `MAE_std`: độ lệch chuẩn qua 5 lần chạy seed 41–45 để xem mô hình có ổn định không.)*
2. **MSE (*Sai số bình phương trung bình*, đơn vị `(USD/lb)²`):** Bình phương sai số từng ngày rồi lấy trung bình (`MSE test = RMSE test²`, **không** dùng MSE trên thang chuẩn hóa lúc train). Phạt rất nặng các ngày đoán lệch lớn — càng thấp càng tốt.
3. **RMSE (*Căn bậc hai sai số bình phương trung bình*, đơn vị `USD/lb`):** Lấy căn bậc hai của MSE để quay về đúng đơn vị đô/pound, nhưng vẫn nhạy với các ngày đoán hụt mạnh hơn MAE — càng thấp càng tốt.
4. **MAPE (*Sai số phần trăm tuyệt đối trung bình*, đơn vị `%`):** Trung bình mỗi ngày đoán lệch bao nhiêu phần trăm so với giá đồng thực tế — dễ hình dung độ lệch tương đối, càng thấp càng tốt.
5. **R² (*Hệ số xác định*, không đơn vị):** Đo mức độ đường dự báo bám sát đường giá thật (tối đa là `1`; càng gần `1` càng bám sát; có thể **âm** nếu đoán tệ hơn cả vẽ một đường ngang bằng giá trung bình).
   - *Cảnh báo quan trọng:* Giá đồng biến động quanh nền cao nên ngay cả mốc **Naive** (lấy giá hôm qua) ở 90/10 cũng đạt tới `R² = 0,9579`. Vì vậy không bao giờ chỉ nhìn mỗi R² cao để khen mô hình.

#### Chỉ số hướng & so sánh với Naive
6. **DA (`%` — *Directional Accuracy*, độ chính xác hướng):** Tỷ lệ phần trăm số phiên mô hình đoán đúng chiều **giá tăng hay giảm** so với hôm qua. Mức **`50%`** tương đương tung đồng xu; bài của bạn có kèm **kiểm định nhị thức (`p DA`)** để kiểm tra xem DA có thật sự khác `50%` hay chỉ ngẫu nhiên.
7. **ΔMAE vs Naive (`%`):** Mức chênh lệch phần trăm MAE của mô hình so với Naive — **âm là tốt hơn Naive, dương là kém hơn Naive**. *(Ví dụ `+0,48%` nghĩa là sai số cao hơn Naive `0,48%`.)*

#### Hai phép kiểm định ý nghĩa thống kê (trả lời câu hỏi “hơn/kém thật hay do ăn may?”)
8. **Kiểm định Diebold–Mariano có hiệu chỉnh tự tương quan (`DM-HAC`):**
   - Dùng để so sánh chuỗi sai số **từng ngày** giữa hai mô hình (trong bài của bạn là so từng mô hình với **Naive**, trên cả sai số tuyệt đối **L1** ứng với MAE và sai số bình phương **L2** ứng với RMSE).
   - **HAC (Newey–West lag 5) + hiệu chỉnh HLN:** xử lý việc sai số của các ngày liền kề có thể liên quan nhau và hiệu chỉnh cho cỡ mẫu hữu hạn.
   - Cách đọc: nếu `p < 0,05` và sai số mô hình nhỏ hơn Naive → **Thắng có ý nghĩa (`W`)**; nếu `p < 0,05` và sai số lớn hơn Naive → **Thua có ý nghĩa (`L`)**; nếu `p ≥ 0,05` → **chưa đủ bằng chứng khác nhau (`T`)**, không có nghĩa là hai mô hình ngang nhau.
9. **Kiểm định Wilcoxon Signed-Rank + hiệu chỉnh Holm–Bonferroni (dùng ở phần tổng hợp cả nhóm, Slide 26–27):**
   - Khi so nhiều mô hình cùng lúc qua nhiều bộ biến và nhiều seed (6 FS × 5 seed × 2 mốc = 60 cặp ghép), nhóm dùng kiểm định phi tham số **Wilcoxon** (không đòi hỏi phân phối chuẩn) và hiệu chỉnh **Holm** để tránh lỗi thử quá nhiều cặp rồi ăn may trúng 1 cặp có `p < 0,05`. 60 cặp này không phải 60 giai đoạn độc lập. Hạng xếp theo **số thắng trừ số thua có ý nghĩa**, không theo MAE trung bình.

---

## 3. Ba slide của Huy: đang hiển thị gì và số đầy đủ

### Slide 20: ý tưởng và cơ chế
- Sơ đồ pipeline. Nhánh trên: Auto-ARIMA chạy trên giá đồng rồi tính phần dư. Nhánh dưới: 6 bộ biến → chuẩn hóa → cửa sổ 22 phiên → GRU 64 → GRU 32 → Dense 16 → Dense 1 → cộng lại với ARIMA.
- Ba hộp dưới: ① công thức Zhang (2003); ② "Holdout 80/20 & 90/10, ARIMA(0,1,0) được chọn"; ③ bộ biến chỉ đổi đầu vào GRU (FS03/FS05 bỏ Copper).

### Slide 21: so với GRU đoán thẳng và Naive (bản gọn)
- Hai ô xanh lá: −0,307 (Holdout) và −0,263 (WF-63) USD/lb; mỗi ô ghi thấp hơn GRU Direct ở 120/120 cặp.
- Một bảng 90/10, 6 dòng, 4 cột số: MAE, R², DA, DM-HAC. MSE, RMSE, MAPE không in trên slide, xem bảng ② dưới đây.
- Thông điệp: giảm mạnh sai số so với GRU Direct, nhưng chưa thắng Naive có ý nghĩa (0/120 lượt ở mỗi giao thức).

### Slide 22: 6 bộ biến và cách huấn luyện (bản gọn)
- Trái: đường giá thật, Hybrid và GRU Direct (FS01, 90/10, Holdout). Phải: cột % MAE cao hơn Naive của 6 bộ.
- Ba ô: ① FS01 thấp nhất, FS03 kém nhất (90/10); ② WF-63 thấp hơn ở 80/20, cao hơn ở 90/10, chưa đủ bằng chứng khác nhau; ③ Expanding +4,55%, Recency +6,18%, WF-63 +7,26%, Rolling +32,45%.
- Thông điệp: FS01 thấp nhất trong 6 bộ; Expanding có trung bình 6 bộ thấp nhất (90/10).

### Bảng dịch nhanh ký hiệu trên Slide 20 sang lời nói miệng
*(Khi trình bày **không** đọc ký hiệu toán thành lời; chỉ liếc màn hình và nói đúng cụm tiếng Việt bên phải)*

| Ký hiệu hiện trên Slide 20 | Miệng nói thành lời tự nhiên |
|---|---|
| yₜ | “giá đồng thực tế của ngày hôm nay” |
| yₜ₋₁ | “giá đóng cửa của ngày hôm qua” |
| ŷₜ(ARIMA) | “mức giá mà ARIMA dự báo sơ bộ” |
| rₜ = yₜ − ŷₜ(ARIMA) | “phần sai số còn dư lại — tức lấy giá thật trừ đi mức giá ARIMA đoán” |
| r̂ₜ | “phần bù mà mạng GRU dự đoán thêm” |
| ŷₜ = ŷₜ(ARIMA) + r̂ₜ | “giá dự báo cuối cùng bằng mức giá ARIMA đoán cộng thêm phần bù của mạng GRU” |
| ΔCopperₜ | “mức tăng hoặc giảm giá đồng so với ngày hôm qua” |
| `ARIMA(0, 1, 0)` | “ARIMA bậc không–một–không — tức lấy luôn giá hôm qua làm mức dự báo cho hôm nay” |
| Δ ở Slide 21 | “mức chênh giữa mô hình lai và GRU đoán trực tiếp” |

*Chữ `r` nhỏ trong hình ô GRU là **cổng đặt lại** (reset gate), không phải phần dư.*

---

### Số đầy đủ của Slide 21 (nguồn: `reports/hybrid_arima_gru/results_by_seed.csv` & `results.csv`)

**Bảng ① — `Δ = Hybrid ARIMA–GRU − GRU Direct` (trung bình 120 cặp ghép)**
| Giao thức (120 cặp) | ΔMAE (`USD/lb`) | ΔMSE (`(USD/lb)²`) | ΔRMSE (`USD/lb`) | ΔMAPE (`điểm %`) | ΔR² | ΔDA (`điểm %`) |
|---|---:|---:|---:|---:|---:|---:|
| **Holdout Expanding** | −0,306776 | −0,218126 | −0,338076 | −4,958282 | +2,274592 | +1,91 |
| **Walk-Forward 63** | −0,263069 | −0,170811 | −0,284142 | −4,275580 | +1,943490 | +0,90 |

**Bảng ② — Giá trị tuyệt đối tại mốc chính `90/10` (271 phiên, TB 5 seed)**
| Mô hình (90/10) | MAE (`USD/lb`) | MSE | RMSE (`USD/lb`) | MAPE (`%`) | R² | DA (`%`) | DM-HAC vs Naive (L1, p < 0,05) |
|---|---:|---:|---:|---:|---:|---:|---|
| **Naive / ARIMA(0,1,0)** | 0,07708 | 0,01021 | 0,10103 | 1,278 | 0,9579 | — | Mốc chuẩn |
| **Hybrid Holdout — FS01** | **0,07745** | 0,01029 | 0,10142 | 1,284 | 0,9575 | 48,71 | `0W / 2L` (5 seed) |
| **Hybrid Holdout — TB 6 FS** | 0,08058 | 0,01108 | 0,10514 | 1,336 | 0,9542 | 49,69 | `0W / 17L` (30 lượt) |
| **Hybrid WF-63 — FS01** | **0,07789** | 0,01039 | 0,10195 | 1,290 | 0,9571 | 48,27 | `0W / 1L` (5 seed) |
| **Hybrid WF-63 — TB 6 FS** | 0,08268 | 0,01181 | 0,10841 | 1,372 | 0,9513 | 49,45 | `0W / 24L` (30 lượt) |
| **GRU Direct (Holdout, TB 6 FS)** | 0,38196 | 0,23068 | 0,44736 | 6,221 | 0,0476 | 49,29 | `0W / 30L` (30 lượt) |

*Đọc bảng ① cho đúng:* MAE, MSE, RMSE, MAPE và R² tốt hơn ở **120/120** cặp của mỗi giao thức; riêng DA chỉ tăng trung bình, cụ thể tăng ở **76/120** cặp (Holdout) và **63/120** cặp (WF-63). R² chênh lớn vì Direct có nhiều trường hợp R² âm rất sâu.

### Số đầy đủ của Slide 22 (nguồn: `reports/hybrid_arima_gru/results.csv` & `schemes_90_10.csv`)

**6 bộ đặc trưng ở mốc chính `90/10` (TB 5 seed, Naive MAE = `0,07708 USD/lb`)**
| Bộ biến | Holdout MAE | Δ vs Naive | WF-63 MAE | Δ vs Naive | Ghi chú |
|---|---:|---:|---:|---:|---|
| **FS01 (Copper)** | **0,07745** | **+0,48%** | **0,07789** | **+1,05%** | **Tốt nhất ở cả 2 giao thức**, độ lệch giữa seed rất nhỏ (`0,0005–0,0006`) |
| FS06 (Cu+Al+Tin+WTI) | 0,07844 | +1,77% | 0,07989 | +3,65% | Đứng thứ 2 |
| FS05 (Metals Exo) | 0,08071 | +4,72% | 0,08100 | +5,09% | Bỏ Copper trong GRU, vẫn giữ ARIMA của Copper |
| FS02 (Paper+Cu) | 0,08110 | +5,21% | 0,08360 | +8,46% | Nhóm biến bài báo + Copper |
| FS04 (Metals+Cu) | 0,08245 | +6,97% | 0,08150 | +5,74% | Kim loại mở rộng + Copper |
| **FS03 (Paper Exo)** | **0,08334** | **+8,13%** | **0,09218** | **+19,59%** | **Kém nhất**; ở Holdout dao động giữa seed lớn nhất (`std 0,0066`). Ở WF-63, FS02 (`0,0052`) dao động lớn hơn FS03 (`0,0050`) |
| **TB 6 FS** | **0,08058** | **+4,55%** | **0,08268** | **+7,26%** | |

**4 chiến lược huấn luyện ở mốc `90/10` (TB 6 FS, `ΔMAE vs Naive %`)**
- **Holdout Expanding:** `+4,55%` *(TB 6 FS thấp nhất; FS01 `+0,48%`)*
- **Holdout Recency-Weighted:** `+6,18%` *(FS01 `+0,32%`; có đúng `1/120` lượt thắng Naive có ý nghĩa ở FS01 seed 42 với MAE `0,07652`, nhưng cùng cấu hình đó seed 44 và 45 lại thua có ý nghĩa, nên không coi là thắng)*
- **Walk-Forward 63:** `+7,26%` *(FS01 `+1,05%`)*
- **Holdout Rolling 756:** `+32,45%` *(kém rõ nhất; riêng FS03 `+101,22%`, MAE `0,15510`, std `0,0902`; trung bình bị kéo lên bởi 2/5 seed `0,237` và `0,267`, ba seed kia `0,079–0,108`)*
- *Kiểm định:* Expanding và Recency chưa đủ bằng chứng khác nhau (`p Holm = 0,177`); cả hai đều tốt hơn Rolling 756 có ý nghĩa.

*(So sánh thêm ở mốc dài `80/20`, 542 phiên: **Walk-Forward 63** có TB 6 FS `+5,98%` / `0,07313`, thấp hơn **Holdout Expanding** `+9,79%` / `0,07576`. Wilcoxon riêng từng mốc chưa đủ bằng chứng khác nhau: `p` thô `0,271` ở 80/20 và `0,058` ở 90/10.)*

*(FS01 thấp nhất ở 7/8 tổ hợp giao thức × mốc chia; ngoại lệ là Holdout 80/20, FS06 `+4,08%` tốt hơn FS01 `+5,43%`.)*

---

## 4. Bộ 14 câu hỏi phản biện (Q&A) thầy hay hỏi — trả lời bằng lời thường

1. **Thầy hỏi: “Trong ARIMA(0,1,0), con số `d = 1` và hai số `0` có ý nghĩa gì?”**  
   - *Trả lời:* Dạ, `d = 1` là lấy giá ngày hôm nay trừ giá ngày hôm qua một lần để khử xu hướng tăng trôi dần của giá đồng, giúp chuỗi dao động ổn định trở lại (chuỗi dừng — giống kết quả kiểm định ADF ở phần EDA). Còn hai số `0` là `p = 0` và `q = 0`, nghĩa là sau khi trừ xong thì mức tăng giảm ngày mai không đoán được theo cách tuyến tính từ giá trị hay sai số của những ngày trước; cấu hình được chọn cũng không có hằng số trôi, nên dự đoán phần chênh lệch bằng 0 — thành ra giá ARIMA dự báo đúng bằng giá hôm qua.

2. **Thầy hỏi: “Vậy phần dư (Residual) của Hybrid ARIMA–GRU khác gì Residual của iTransformer hay LSTM ở các slide trước?”**  
   - *Trả lời:* Dạ khác ở mức nền đem đi trừ ạ. Nhánh Residual của các bạn khác luôn lấy giá hôm nay trừ trực tiếp giá hôm qua. Còn mô hình lai của em lấy giá hôm nay trừ đi **mức giá mà ARIMA dự báo**. Hai cách này **trùng nhau** khi Auto-ARIMA chọn bậc `(0, 1, 0)` (như ở Holdout 80/20, 90/10 và 5 gập đầu walk-forward), nhưng sẽ **khác nhau** ở những đoạn ARIMA chọn bậc khác, ví dụ `(2, 1, 2)` ở Holdout 92,5/7,5 và 95/5.

3. **Thầy hỏi: “Tại sao trên sơ đồ ở bước đánh giá em chỉ kiểm định DM-HAC với Naive mà không so riêng với ARIMA thuần?”**  
   - *Trả lời:* Dạ, ở Holdout 80/20 và 90/10 (và 5 gập đầu của walk-forward), ARIMA trùng hệt Naive nên so với Naive cũng là so với ARIMA. Ở Holdout 92,5/7,5 và 95/5, ARIMA chọn `(2, 1, 2)`; kiểm định DM giữa ARIMA thuần với Naive cho `p = 0,25` và `0,75`, tức chưa đủ bằng chứng khác nhau. Em chưa chạy kiểm định trực tiếp Hybrid với ARIMA ở các mốc đó. Nhóm thống nhất lấy Naive làm mốc chuẩn chung cho cả bài.

4. **Thầy hỏi: “Kết quả không thắng được mốc lấy giá hôm qua (Naive) thì làm mô hình lai này có giá trị gì không?”**  
   - *Trả lời:* Dạ, kết quả cho thấy cách đặt mục tiêu ảnh hưởng rất lớn, và chỉ ra giới hạn của mô hình trên giá đồng theo ngày. Thứ nhất, nếu không so với Naive mà chỉ nhìn R² gần 0,96 sẽ rất dễ kết luận sai. Thứ hai, so với mạng GRU đoán thẳng mức giá, trên FS01 ở Holdout 90/10 sai số giảm từ `0,338` xuống `0,07745 USD/lb`. Thứ ba, trong thiết kế của em, thêm biến hàng hóa vào GRU chưa giúp dự báo phần dư tốt hơn. Em không nói là mô hình vượt Naive.

5. **Thầy hỏi: “Tại sao thêm các biến ngoại sinh như dầu, vàng, bạc, nhôm, thiếc vào GRU lại làm kết quả tệ đi?”**  
   - *Trả lời:* Dạ, phần dư của ARIMA giống hệt nhau ở cả 6 bộ biến; cái kém đi là khả năng GRU dự báo phần dư đó. Một khả năng là khi nhồi thêm nhiều cột ở dạng mức giá, mạng học phải những tương quan không còn đúng ở giai đoạn sau (*overfitting*), nhưng em chưa thử riêng nguyên nhân này. Ở 90/10, cả năm bộ còn lại đều có sai số cao hơn FS01.

6. **Thầy hỏi: “FS03 và FS05 không có cột Copper, sao sai số vẫn thấp quanh `0,081–0,083` chứ không sập nặng như Direct (`0,50–0,56`)?”**  
   - *Trả lời:* Dạ chính là điểm em ghi ở mục 3 trên Slide 20 ạ. Với FS03 và FS05, em chỉ bỏ lịch sử giá đồng khỏi đầu vào của **mạng GRU**, còn nhánh **ARIMA** ở phía trên vẫn chạy trên giá đồng để tạo mức nền ban đầu. Vì mức nền đã neo sát giá thị trường rồi, mạng GRU dù đoán phần dư kém hơn một chút cũng chỉ làm sai lệch thêm vài xu chứ không bị trượt cả nền giá xuống sâu như cách đoán trực tiếp.

7. **Thầy hỏi: “Sao Walk-Forward 63 lại tốt hơn Holdout ở 80/20 nhưng lại kém hơn ở 90/10? Và sao Rolling 756 lại tệ nhất?”**  
   - *Trả lời:* Dạ em chưa tách riêng nguyên nhân. Ở `80/20` (542 phiên), TB 6 FS của Walk-Forward thấp hơn (`+5,98%` so với `+9,79%`); ở `90/10` thì cao hơn (`+7,26%` so với `+4,55%`); Wilcoxon riêng từng mốc chưa đủ bằng chứng nói hai cách khác nhau. Ở 90/10 đây **không phải do thiếu dữ liệu**, vì từ gập 6 Walk-Forward dùng nhiều dữ liệu hơn Holdout. Phần chênh nằm chủ yếu ở gập 6 đến 9, nơi ARIMA đổi bậc, mạng học ít vòng hơn (tối đa `45` thay vì `65`) và train lại nhiều lần, nhưng em chưa thử riêng từng yếu tố. Còn `Rolling 756` có ít mẫu nhất, nhưng trung bình cũng bị vài lần chạy kéo lên: với FS03 (`+101,22%`), hai lần chạy lên khoảng `0,237` và `0,267`, ba lần còn lại từ `0,079` đến `0,108`.

8. **Thầy hỏi: “Làm sao em đảm bảo không bị rò rỉ dữ liệu (*data leakage*) khi chạy Auto-ARIMA và chuẩn hóa?”**  
   - *Trả lời:* Dạ em kiểm soát ở ba chỗ ạ: (1) Auto-ARIMA chỉ được nhìn giá đồng **trước tập kiểm tra** để chọn bậc và khớp tham số, dự báo ngày t chỉ dùng dữ liệu tới ngày t−1 và trong notebook có ô tự kiểm tra rò rỉ; (2) Hai bộ chuẩn hóa MinMax cho đầu vào X và mục tiêu phần dư chỉ khớp trên phần huấn luyện trước tập validation; (3) Khi chạy Walk-Forward mỗi 63 phiên, ở đầu mỗi gập em đều khớp lại scaler, chạy lại Auto-ARIMA và huấn luyện lại mạng GRU từ đầu. *(Nếu hỏi sâu: ARIMA khớp cả đoạn validation, nên validation không hoàn toàn độc lập với ARIMA; test thì không bị dùng.)*

9. **Thầy hỏi: “Tại sao em dùng mạng GRU mà không dùng LSTM, và siêu tham số (64–32, lr 0,001) chọn theo tiêu chí gì?”**  
   - *Trả lời:* Dạ GRU là biến thể gọn hơn của LSTM (gộp thành 2 cổng Reset/Update và 1 trạng thái ẩn thay vì 3 cổng), giảm số tham số nên nhẹ hơn khi em phải chạy tổng cộng 900 lần huấn luyện (gồm cả Hybrid và Direct). Em không chạy Hybrid với LSTM nên không kết luận GRU tốt hơn. Về siêu tham số (`64 → 32`, Dropout `0,2`, Dense `16 → 1`, Adam `0,001`), em giữ đúng khung nền GRU không SA của Module 1 và cố định ngay từ đầu — không chỉnh theo tập test — để đảm bảo ghép so sánh công bằng với cả nhóm.

10. **Thầy hỏi: “Trong bảng kiểm định Wilcoxon 7×7 của cả nhóm (báo cáo benchmark; Slide 26–27 không ghi hạng), tại sao Hybrid ARIMA–GRU của em đứng hạng 6–7?”**  
    - *Trả lời:* Dạ, hạng tính theo số trận thắng trừ thua có ý nghĩa trên 60 cặp (6 bộ biến × 5 seed × 2 mốc), không theo MAE trung bình. Hai cấu hình của em đều thua hai cấu hình Walk-Forward LSTM và iTransformer, và thua gần như khắp nơi chứ không riêng FS02–FS05: PP4 Expanding thấp hơn ở `47/60` cặp (so với Holdout) và `56/60` (so với WF-63), PP4 Rolling `45/60` và `52/60`, iTransformer `48/60` và `54/60`. Với PP2 và giữa hai cấu hình của em thì chưa đủ bằng chứng khác nhau. MAE trung bình của em (`0,07790` và `0,07817`) thấp hơn SA-LSTM (`0,07940`) và TPE-LSTM (`0,08096`) vì PP2 có vài lượt rất tệ kéo trung bình lên. 60 cặp này cũng không phải 60 giai đoạn độc lập.

11. **Thầy hỏi: “GRU có đóng góp gì không, hay chỉ nhờ ARIMA?”**
    - *Trả lời:* Dạ, ở Holdout 90/10, ARIMA là `0,07708` còn Hybrid FS01 là `0,07745`, nên cộng thêm GRU chưa làm tốt hơn ARIMA. Lợi ích lớn so với Direct chủ yếu đến từ việc đặt lại bài toán quanh một mức nền.

12. **Thầy hỏi: “FS01 luôn tốt nhất à?”**
    - *Trả lời:* Dạ không hẳn. FS01 thấp nhất trong sáu bộ ở bảy trên tám tổ hợp giao thức và mốc chia. Ngoại lệ là Holdout 80/20, FS06 (`+4,08%`) tốt hơn FS01 (`+5,43%`).

13. **Thầy hỏi: “Có lượt nào thắng Naive không?”**
    - *Trả lời:* Dạ, Holdout Expanding và Walk-Forward thì không. Tính cả bốn chiến lược ở 90/10 thì có đúng một trên 120 lượt: Recency, FS01, seed 42. Nhưng cùng cấu hình đó, seed 44 và 45 lại thua có ý nghĩa, nên em không coi là thắng.

14. **Thầy hỏi: “Bài báo gốc có dùng Naive không? Sao em lấy Naive làm mốc?”**
    - *Trả lời:* Dạ, bài báo gốc (Chen và cộng sự 2023) không có Naive, đây là mốc nhóm thêm vào. Bài gốc chỉ báo MSE và so các cấu hình LSTM do SA tìm ra với nhau, nên chưa biết mô hình có hơn việc lấy luôn giá hôm qua hay không. Với giá đồng theo ngày, giá hôm qua đã dự báo rất sát (R² `0,9579` ở 90/10), nên nhóm lấy nó làm mốc tối thiểu. Ở Holdout 80/20 và 90/10, Auto-ARIMA cũng tự chọn `ARIMA(0,1,0)`; bài giảng Chương 5 trang 54 gọi đó là mô hình bước ngẫu nhiên.

---

## 5. Nguồn số và việc còn treo

### 5.1. File nguồn (trong repo `copper-price-analysis`)
| Nội dung | File |
|---|---|
| Kết quả PP5 theo cấu hình và theo lần chạy | `reports/hybrid_arima_gru/results.csv`, `results_by_seed.csv` |
| Bốn chiến lược ở 90/10 | `reports/hybrid_arima_gru/schemes_90_10.csv` |
| Dự báo từng phiên của biểu đồ Slide 22 | `reports/hybrid_arima_gru/predictions_FS01_CU_0.9_expanding.csv` |
| Báo cáo PP5 | `reports/hybrid_arima_gru/hybrid_arima_gru_summary_report.md` |
| So sánh cả nhóm, Wilcoxon | `reports/benchmark/group_benchmark_report.md`, `group_wilcoxon_signed_rank_tests.csv` |
| Dữ liệu và giao thức | `docs/methods/data-and-protocol.md` |
| Notebook của Huy | `notebooks/04_modeling/hybrid_arima_gru/04_hybrid_arima_gru.ipynb` |

### 5.2. Việc còn treo
- `hybrid_arima_gru_summary_report.md` còn 4 chỗ chưa đúng: giải thích vì sao Holdout hơn WF ở 90/10; p của ARIMA ở 95/5 ghi 0,76 (CSV 0,7548 → 0,75); FS01 trên 542 phiên ghi 0,07123 (tính trên 542 phiên là 0,07108); câu "FS02–FS06 đều kém FS01" sai ở Holdout 80/20 (FS06 tốt hơn).
- Slide của bạn khác, nên báo nhóm: Slide 24 còn dòng "số Canva cũ cần đối soát"; ghi chú Slide 23 còn "deck 25 slide".
