# Quyết định chung đã chốt

Chỉ ghi quyết định **chung**. Quyết định của một phương pháp ghi ở mục "Quyết định" của file trong `docs/agent/methods/`. Chỉ thêm khi đã chốt; bị thay thế thì xóa dòng cũ, dòng mới ghi "thay quyết định ngày X" (git còn bản cũ).

## Quy trình và phạm vi
| Ngày | Quyết định | Lý do | Đã loại |
|---|---|---|---|
| 2026-11-14 (sửa 2026-11-20) | Repo nhóm chỉ đọc, trừ `huy task/` khi Huy yêu cầu; agent không commit, push | Không đụng phần của bạn khác | Sửa thẳng trong repo nhóm |
| 2026-11-29 | Tổng hợp source cả nhóm ở thư mục này, repo nhóm giữ nguyên; chỉ lấy bản chính thức, bảng và hình tổng hợp (quy trình ở skill `sync-group-repo`) | Nhóm đã làm xong, cần bản sạch để viết báo cáo, slide | Chép đủ 1,9 GB; chỉ lấy phần Huy |
| 2026-11-29 | Notebook theo bước CRISP-DM, bước mô hình chia theo phương pháp; kết quả cùng tên phương pháp | Nhìn tên biết nội dung, không phụ thuộc người làm | Chia theo người; theo loại file |
| 2026-11-29 | Notebook bạn khác chép nguyên byte, chỉ đổi tên; riêng notebook Huy và kiểm thử sửa đường dẫn | Số liệu chắc chắn khớp bản nhóm | Tách code ra `src/`; sửa đường dẫn mọi notebook |
| 2026-11-29 | Lấy thêm bảng tổng hợp V20–V25 trong `old-notebooks/results` của Khoa | Notebook chính thức 02, 04, 05 không có output; số SA-LSTM chỉ ở đó | Bỏ hết `old-notebooks` |
| 2026-12-01 | Đẩy toàn bộ repo (gồm `AGENTS.md`, `CLAUDE.md`, `docs/`, `reports/`, `paper/`) lên repo GitHub riêng tư `JohnnyPhan1712/copper-price-analysis` (thay các quyết định ngày 2026-11-29 về không remote và lọc `.gitignore`) | Cần đủ ngữ cảnh khi làm trên cloud và chia sẻ được cho thành viên nhóm | Giữ chỉ ở máy; lọc `.gitignore` bỏ `docs/` và `AGENTS.md` |
| 2026-11-29 | Thêm notebook V21, V22 SA-LSTM của Khoa (nguyên byte) | Notebook SA chính thức không có output, benchmark dẫn V21/V22 | Chỉ giữ bản chính thức |

## Dữ liệu và giao thức
| Ngày | Quyết định | Lý do | Đã loại |
|---|---|---|---|
| 2026-11-19 | Dữ liệu chính là bộ của Khoa (Investing.com, 2.710 phiên, 13/01/2016–13/11/2026, 9 hàng hóa) | So được với kết quả của Khoa | Bộ Kaggle 2006–2026 |
| 2026-11-29 | Tên theo nhóm: `data/processed/dataset_9_commodities_daily.csv`; `data/raw/` là 9 CSV gốc | Bản ghép không phải dữ liệu thô; hai file giống hệt nhau | Giữ `commodities_9_daily.csv` |
| 2026-11-27 | Giao thức thực nghiệm theo tài liệu, notebook của Khoa (chi tiết ở `docs/agent/methods/data-and-protocol.md`); khi làm rõ việc mới phải nêu cả walk-forward | Khoa là người nhận xét, kiểm tra | Cách của các thành viên khác |

## Tài liệu và báo cáo
| Ngày | Quyết định | Lý do | Đã loại |
|---|---|---|---|
| 2026-11-19 | Bốn mô hình trong khung chương 4 chỉ để sẵn; đổi đề mục theo mô hình nhóm chạy, đề xuất rồi chờ đồng ý | Người dùng xác nhận | Chạy đủ 4 mô hình khung |
| 2026-12-08 | `docs/notes/` là kho tài liệu người dùng tự thêm: agent không quan tâm, không cập nhật (trừ khi người dùng yêu cầu đọc/sửa); khi commit/push thì đưa theo chung; xóa `docs/notes/index.md` (thay quyết định ngày 2026-11-27) | Người dùng chốt để tự quản lý kho ghi chú thoải mái | Duy trì mục lục `index.md` và hỏi về thay đổi trong `notes/` |
| 2026-11-29 | Agent tự ghi bộ nhớ rồi báo; hỏi trước khi sửa quy tắc, cấu trúc, báo cáo Word, `notes/` (thay quy tắc hỏi mọi thay đổi) | Đỡ duyệt lẻ | Tự chủ hoàn toàn; hỏi mọi thay đổi |
| 2026-11-29 | Hỏi người dùng từng câu, kèm đề xuất và lựa chọn | Người dùng muốn trả lời nhanh | Gửi nhiều câu hỏi một lúc |
| 2026-12-13 | Chuyển báo cáo đồ án tại `paper/` từ `IEEEtran` 2 cột sang mẫu chính thức **Springer LNCS** (`llncs.cls` v2.24, `splncs04.bst`, 1 cột 12.2\,cm) theo bộ template giảng viên ở `docs/inputs/templates/` (thay quyết định ngày 2026-12-08 về `IEEEtran`), và cố định yêu cầu của giảng viên cho Mục 4: mỗi phương pháp phải tóm tắt đủ 3 trục (lý thuyết chính, kiến trúc mô hình đã xây dựng, thông số/tham số cài đặt khớp mã nguồn) — không được rút bỏ trong các đợt sửa theo phản biện sau | Yêu cầu bắt buộc của giảng viên hướng dẫn; giữ XeLaTeX tiếng Việt và toàn bộ kiểm chứng số liệu từ `reports/` | Giữ bố cục `IEEEtran` 2 cột hoặc chỉ nêu tên mô hình mà thiếu lý thuyết/thông số cài đặt |
| 2026-12-08 | Nguồn số liệu chính cho báo cáo LaTeX dùng bộ mới nhất sau commit `430d395` và bảng tách nhóm `reports/evaluation/grouped_comparison/`, kết hợp CSV nguồn EDA, PP1, Walk-Forward | Khớp kết quả iTransformer chạy lại mới nhất và trả lời trực tiếp góp ý của thầy ngày 01/12 | Bám `reports/benchmark/` cũ (số iTransformer trước `430d395`) |
| 2026-12-13 | Chuyển khung hỗ trợ agent từ ECC sang `pstack` và `johnny-mode` (thay quyết định ngày 2026-11-29 về ECC): tinh gọn `docs/agent/` còn 4 thành phần chuẩn (`progress.md`, `decisions.md`, `methods/`, `plans/`), xóa `conventions.md` (trùng với `README.md` và `data-and-protocol.md`), chuyển quy trình `group-repo.md` sang skill `.claude/skills/sync-group-repo/`, thêm `tests/verify_repo.py` và skill `.claude/skills/verify-project/` (nối junction `.agents/skills` cho Antigravity và Codex) | Chuẩn hóa khung `docs/agent/` dùng chung được cho mọi dự án, tách quy trình thao tác sang skill và mã hóa kiểm tra lặp lại thành script chạy thật | Giữ khung ECC cũ, giữ file `conventions.md` trùng lặp, để quy trình đồng bộ trong `docs/agent/` |
| 2026-12-13 | Tổ chức lại `docs/` và phân lớp thư mục gốc (thay cấu trúc `docs/references/` và quyết định 2026-11-29 về `docs/notes/archived/`): gom mọi tài liệu đầu vào (`base-paper/`, `lectures/`, `samples/`, `templates/` gồm zip template LaTeX mới của giảng viên) vào `docs/inputs/`; xóa hẳn báo cáo Word khung cũ (`docs/notes/archived/reports/`) và kế hoạch `2026-12-08-latex-report.md` đã xong; giữ `docs/notes/` trống cho ghi chú cá nhân; thư mục gốc tách mã nguồn thực nghiệm (`data/`, `notebooks/`, `reports/`, `tests/`) với sản phẩm nộp (`paper/` và sản phẩm mới khi phát sinh), giữ `grouped_comparison/` trong `reports/evaluation/` | Tách rõ nguồn đầu vào, khung agent và sản phẩm đầu ra; giữ nguyên 1.664 đường dẫn thực nghiệm trong `SOURCES.csv` và script Python | Đưa `grouped_comparison/` ra gốc ngay; giữ bản Word khung cũ trong `archived/` |

## Sửa lỗi agent
| Ngày | Sai | Đúng |
|---|---|---|
| 2026-12-01 | Đọc trực tiếp ký hiệu toán (`ŷ_t^ARIMA`, `r_t`, `ΔCopper_t`...) trong lời thoại thuyết trình | Viết lời thuyết trình hoàn toàn bằng văn nói tiếng Việt tự nhiên; chỉ mở ngoặc hoặc lập bảng dịch ký hiệu để đối chiếu với slide |
| 2026-12-11 | Sửa báo cáo theo bản phản biện nhưng tự bỏ qua vài mục làm được (chú thích Bảng VII, bootstrap, bảng iTransformer theo cửa sổ, bố cục) mà không nói rõ | Làm hết mọi mục làm được; mục cần chạy lại hay cần người dùng quyết thì liệt kê từng mục trong câu trả lời, kèm lý do |
| 2026-12-01 | Tự rút gọn phần kiến thức, ví dụ người dùng đưa vào khi soạn nội dung thuyết trình | Giữ đầy đủ chi tiết và ví dụ người dùng cung cấp (ưu tiên đủ để đọc hiểu sâu trước, chỉ rút ngắn khi người dùng bảo) |
