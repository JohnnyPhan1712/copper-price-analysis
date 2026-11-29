# Đọc repo nhóm

Repo nhóm nộp chung: `D:\Workspace\Projects\cooper_price_prediction_project` (remote `origin/main` trên GitHub). Quyền xem mục "Repo nhóm chỉ đọc" trong `docs/decision.md`.

## Quyền
- Chỉ đọc. Riêng `huy task/` được sửa khi người dùng yêu cầu.
- Không commit, push, pull. Được `git fetch` (chỉ tải lịch sử, không đổi file trên máy). Đọc nội dung mới bằng `git show origin/main:<đường dẫn>`, xem thay đổi bằng `git log --oneline <mốc>..origin/main`.

## Khi nào tự đọc (không cần người dùng nhắc)
1. **Đầu phiên có làm task thực nghiệm hoặc báo cáo:** `fetch`, so với mốc trong `docs/decision.md`. Báo 2–3 dòng: ai cập nhật gì, có ảnh hưởng task đang làm không.
2. **Trước khi thiết kế/sửa thực nghiệm:** đọc tài liệu Module1 của Khoa (`Module1/Mythos_Copper_Module1_V20_V26.md`, `Module1/offical-notebooks/03_Train_NonSA_Baselines_va_WalkForward.ipynb`) — chuẩn của nhóm.
3. **Trước khi viết số liệu vào báo cáo, chương 4, slide:** đọc `group_benchmark_summary/` (tổng hợp 5 phương pháp PP1–PP5; Hybrid ARIMA–GRU của Huy là PP5).
4. **Trước khi chép bài vào `huy task/`:** so định dạng file kết quả với bảng tổng hợp nhóm để Khoa gộp được.
5. **Khi người dùng hỏi kiến thức môn:** xem `Module1/ON_TAP_BAO_VE_IS403.md` và `doc/` trước khi trả lời.

## Cách xử lý
- Thứ tự tin cậy: tài liệu của Khoa trước, các bạn khác sau. Lệch nhau thì báo người dùng, không tự chọn.
- Người dùng chưa rành môn: giải thích ngắn bằng lời thường; thấy phần của Huy lệch giao thức nhóm (split, số seed, độ đo, walk-forward) thì nói ngay.
- Đọc xong commit mới thì cập nhật mốc commit trong `docs/decision.md`.
