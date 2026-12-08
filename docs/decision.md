# Quyết định chung đã chốt

Chỉ ghi quyết định **chung**. Quyết định của một phương pháp ghi ở mục "Quyết định" của file trong `docs/methods/`. Chỉ thêm khi đã chốt; bị thay thế thì xóa dòng cũ, dòng mới ghi "thay quyết định ngày X" (git còn bản cũ).

## Quy trình và phạm vi
| Ngày | Quyết định | Lý do | Đã loại |
|---|---|---|---|
| 2026-11-14 (sửa 2026-11-20) | Repo nhóm chỉ đọc, trừ `huy task/` khi Huy yêu cầu; agent không commit, push | Không đụng phần của bạn khác | Sửa thẳng trong repo nhóm |
| 2026-11-29 | Tổng hợp source cả nhóm ở thư mục này, repo nhóm giữ nguyên; chỉ lấy bản chính thức, bảng và hình tổng hợp (`conventions.md` mục 4) | Nhóm đã làm xong, cần bản sạch để viết báo cáo, slide | Chép đủ 1,9 GB; chỉ lấy phần Huy |
| 2026-11-29 | Notebook theo bước CRISP-DM, bước mô hình chia theo phương pháp; kết quả cùng tên phương pháp | Nhìn tên biết nội dung, không phụ thuộc người làm | Chia theo người; theo loại file |
| 2026-11-29 | Notebook bạn khác chép nguyên byte, chỉ đổi tên; riêng notebook Huy và kiểm thử sửa đường dẫn | Số liệu chắc chắn khớp bản nhóm | Tách code ra `src/`; sửa đường dẫn mọi notebook |
| 2026-11-29 | Lấy thêm bảng tổng hợp V20–V25 trong `old-notebooks/results` của Khoa | Notebook chính thức 02, 04, 05 không có output; số SA-LSTM chỉ ở đó | Bỏ hết `old-notebooks` |
| 2026-11-29 | Git chỉ ở máy, không remote | Quay lại được khi sắp xếp sai | Repo GitHub riêng; không git |
| 2026-11-29 | Đẩy toàn bộ, kể cả lịch sử và `docs/notes/`, lên repo GitHub riêng tư `JohnnyPhan1712/copper-price-analysis` (thay "không remote") | Người dùng chốt, để thêm thành viên nhóm | Bỏ `docs/notes/`, `docs/references/` và đẩy một commit sạch |
| 2026-11-29 | Repo này là source code nộp: lọc file không phải sản phẩm nộp bằng `.gitignore` (agent, `docs/` trừ `methods/`, `reports/slides`, `reports/evaluation`, sơ đồ 03–04), file giữ trên máy (thay phần "đẩy toàn bộ") | Người dùng chốt "Lọc repo này" | Repo nộp riêng |
| 2026-11-29 | Thêm notebook V21, V22 SA-LSTM của Khoa (nguyên byte) | Notebook SA chính thức không có output, benchmark dẫn V21/V22 | Chỉ giữ bản chính thức |

## Dữ liệu và giao thức
| Ngày | Quyết định | Lý do | Đã loại |
|---|---|---|---|
| 2026-11-19 | Dữ liệu chính là bộ của Khoa (Investing.com, 2.710 phiên, 13/01/2016–13/11/2026, 9 hàng hóa) | So được với kết quả của Khoa | Bộ Kaggle 2006–2026 |
| 2026-11-29 | Tên theo nhóm: `data/processed/dataset_9_commodities_daily.csv`; `data/raw/` là 9 CSV gốc | Bản ghép không phải dữ liệu thô; hai file giống hệt nhau | Giữ `commodities_9_daily.csv` |
| 2026-11-27 | Giao thức thực nghiệm theo tài liệu, notebook của Khoa (chi tiết ở `methods/data-and-protocol.md`); khi làm rõ việc mới phải nêu cả walk-forward | Khoa là người nhận xét, kiểm tra | Cách của các thành viên khác |

## Tài liệu và báo cáo
| Ngày | Quyết định | Lý do | Đã loại |
|---|---|---|---|
| 2026-11-19 | Bốn mô hình trong khung chương 4 chỉ để sẵn; đổi đề mục theo mô hình nhóm chạy, đề xuất rồi chờ đồng ý | Người dùng xác nhận | Chạy đủ 4 mô hình khung |
| 2026-12-08 | `docs/notes/` là kho tài liệu người dùng tự thêm: agent không quan tâm, không cập nhật (trừ khi người dùng yêu cầu đọc/sửa); khi commit/push thì đưa theo chung; xóa `docs/notes/index.md` (thay quyết định ngày 2026-11-27) | Người dùng chốt để tự quản lý kho ghi chú thoải mái | Duy trì mục lục `index.md` và hỏi về thay đổi trong `notes/` |
| 2026-11-29 | Áp dụng ECC theo Kairo: `progress.md`, `plans/`, đặc tả sống `methods/`, `conventions.md`; bỏ `docs/rules/`, `docs/tasks/`, `docs/README.md` (quy tắc đặt cạnh chỗ áp dụng) | Một nguồn quy tắc, đọc đúng file cần | Giữ `docs/rules/` |
| 2026-11-29 | Agent tự ghi bộ nhớ rồi báo; hỏi trước khi sửa quy tắc, cấu trúc, báo cáo Word, `notes/` (thay quy tắc hỏi mọi thay đổi) | Đỡ duyệt lẻ | Tự chủ hoàn toàn; hỏi mọi thay đổi |
| 2026-11-29 | Tài liệu lỗi thời thì xóa; `docs/notes/archived/` chỉ giữ tư liệu còn đúng (thay quy tắc "không xóa") | Đã có git | Chuyển hết vào archived |
| 2026-11-29 | Hỏi người dùng từng câu, kèm đề xuất và lựa chọn | Người dùng muốn trả lời nhanh | Gửi nhiều câu hỏi một lúc |
| 2026-11-29 | Báo cáo chuyển vào `docs/notes/reports/`, chương đánh số `01-`…`07-`, README ở cuối; agent chỉ đọc, ghi khi người dùng đề cập (thay việc tự cập nhật .md theo tiến độ) | Người dùng chốt, giống Kairo | Để ở `docs/` và agent tự cập nhật |
| 2026-12-01 | Bỏ khối gitignore "Không phải sản phẩm nộp": đưa `AGENTS.md`, `CLAUDE.md`, `docs/` và vài file `reports/` lên GitHub | Người dùng chuyển sang làm trên cloud, cần đủ ngữ cảnh | Giữ trên máy như commit `ef11dc0` |
| 2026-12-08 | Báo cáo đồ án viết bằng LaTeX theo mẫu IEEE 2 cột (`IEEEtran`), tiếng Việt, đặt tại `paper/` ở thư mục gốc; xóa `reports/slides/` và kế hoạch slide cũ | Tách bạch nguyên liệu thực nghiệm (`reports/`) với thành phẩm báo cáo (`paper/`); đã xong giai đoạn slide | Đặt báo cáo trong `reports/paper/` hoặc viết Word 1 cột |
| 2026-12-08 | Nguồn số liệu chính cho báo cáo LaTeX dùng bộ mới nhất sau commit `430d395` và bảng tách nhóm `reports/evaluation/grouped_comparison/`, kết hợp CSV nguồn EDA, PP1, Walk-Forward | Khớp kết quả iTransformer chạy lại mới nhất và trả lời trực tiếp góp ý của thầy ngày 01/12 | Bám `reports/benchmark/` cũ (số iTransformer trước `430d395`) |

## Sửa lỗi agent
| Ngày | Sai | Đúng |
|---|---|---|
| 2026-12-01 | Đọc trực tiếp ký hiệu toán (`ŷ_t^ARIMA`, `r_t`, `ΔCopper_t`...) trong lời thoại thuyết trình | Viết lời thuyết trình hoàn toàn bằng văn nói tiếng Việt tự nhiên; chỉ mở ngoặc hoặc lập bảng dịch ký hiệu để đối chiếu với slide |
| 2026-12-01 | Tự rút gọn phần kiến thức, ví dụ người dùng đưa vào khi soạn nội dung thuyết trình | Giữ đầy đủ chi tiết và ví dụ người dùng cung cấp (ưu tiên đủ để đọc hiểu sâu trước, chỉ rút ngắn khi người dùng bảo) |
