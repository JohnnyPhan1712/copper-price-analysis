# Quyết định và sửa lỗi

Agent đọc file này đầu mỗi phiên. Mỗi mục: tiêu đề, loại (quyết-định | sửa-lỗi), ngày, trạng thái, nội dung, **Lý do**, **Áp dụng khi**. Mục mới thêm cuối file; mục sai thì đổi trạng thái thành `đã cũ (lý do, ngày)`, không xoá.

## Repo nhóm chỉ đọc, trừ `huy task/`
- Loại: quyết-định · Ngày: 2026-11-14 (cập nhật 2026-11-20) · Trạng thái: còn đúng

`D:\Workspace\Projects\cooper_price_prediction_project` là repo nhóm nộp chung (clone): chỉ đọc. Ngoại lệ: thư mục `huy task/` là phần nộp của Huy, agent được tạo/sửa file trong đó khi Huy yêu cầu; không commit/push, Huy tự push. Mọi file khác tạo trong dự án này. Khi nào tự đọc repo nhóm: `docs/rules/group-repo.md`.
**Lý do:** người dùng không muốn đụng vào phần của bạn khác.
**Áp dụng khi:** cần dữ liệu/kết quả từ repo nhóm, hoặc chép bài vào `huy task/`.

Mốc commit đã đọc: `5255682` (28/11/2026; tóm tắt cũ tới `35b9f93` ở `notes/team-results-2026-11-19.md`). Lần sau chỉ xem commit mới hơn mốc này, đọc xong thì cập nhật mốc.

## Dữ liệu chính theo bộ của Khoa
- Loại: quyết-định · Ngày: 2026-11-19 · Trạng thái: còn đúng

Dùng `data/raw/commodities_9_daily.csv` (Investing.com, 2.710 phiên, 13/01/2016 – 13/11/2026, 9 hàng hóa) làm dữ liệu chính. Không dùng bộ Kaggle 2006–2026 (Quân dùng) trừ khi người dùng đổi ý.
**Lý do:** người dùng chốt "hiện tại cứ theo Khoa là chính" để số liệu so được với kết quả của Khoa.
**Áp dụng khi:** chạy mô hình (t002 và các task sau), viết phần dữ liệu ở chương 4.

## Khung chương 4 đổi theo mô hình nhóm làm
- Loại: quyết-định · Ngày: 2026-11-19 · Trạng thái: còn đúng

Bốn mô hình ARIMA, SVR, RNN, RNN+LSTM trong `docs/report/chapter-4.md` (và khung Word, xem `project-is403.md`) chỉ là khung để sẵn. Bảng kết quả và đề mục đổi theo mô hình nhóm thật sự chạy, không bắt nhóm chạy cho đủ 4 mô hình đó.
**Lý do:** người dùng xác nhận khung chỉ để sẵn, đổi theo nhóm.
**Áp dụng khi:** viết chương 3–4; khi nhóm chốt mô hình thì đề xuất sửa đề mục, chờ đồng ý rồi mới sửa.

## Giao thức đánh giá: theo Khoa
- Loại: quyết-định · Ngày: 2026-11-27 · Trạng thái: còn đúng

Khi cần chọn giao thức thực nghiệm (holdout, walk-forward, chia validation, epoch...), làm theo tài liệu/notebook của Khoa (`Module1/Mythos_Copper_Module1_V20_V26.md`, `Module1/offical-notebooks/03_...WalkForward.ipynb`), không theo cách của các thành viên khác. Walk-forward của Khoa: từ mốc 80%, gập 63 phiên, train lại từ đầu mỗi gập, validation 10% cuối trước gập, 45 epoch, patience 7, seed 41–45.
**Lý do:** Khoa là người nhận xét, kiểm tra; cách của các bạn khác còn sai.
**Áp dụng khi:** thiết kế/sửa thực nghiệm cho task của Huy; khi đặt câu hỏi làm rõ task, phải nêu cả walk-forward nếu tài liệu của Khoa có.

## `docs/notes/` là kho của người dùng
- Loại: quyết-định · Ngày: 2026-11-27 · Trạng thái: còn đúng

`docs/notes/` chỉ chứa tài liệu người dùng muốn giữ lại. Agent chỉ đọc khi người dùng nhắc tên file hoặc chủ đề, chỉ ghi khi được bảo; đường dẫn nằm trong `in-progress.md`, `decision.md` không tính là nhắc. Bộ nhớ agent phải đọc thường xuyên (quyết định, sửa lỗi, thông tin dự án) để ở `docs/`.
**Lý do:** người dùng muốn tách kho riêng khỏi bộ nhớ làm việc của agent.
**Áp dụng khi:** ghi nhớ điều gì mới, hoặc định mở một file trong `docs/notes/`.
