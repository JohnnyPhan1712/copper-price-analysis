# Quy ước cấu trúc và đặt tên

Áp dụng cho mọi file trong dự án này. Repo nhóm giữ tên riêng; bảng đối chiếu ở `reports/SOURCES.csv`.

## 1. Cấu trúc
| Thư mục | Chứa gì |
|---|---|
| `data/raw/` | 9 CSV gốc Investing.com, không sửa tay |
| `data/processed/` | Bản ghép `dataset_9_commodities_daily.csv` (dữ liệu chính) và bảng kiểm tra |
| `notebooks/NN_<bước>/` | Notebook theo bước CRISP-DM; bước 04 chia theo phương pháp |
| `reports/<phương pháp>/` | Kết quả của phương pháp, trùng tên thư mục notebook |
| `reports/{eda,evaluation,benchmark,pipelines}/` | Kết quả chung và phân tích tổng hợp (`evaluation/grouped_comparison/`) |
| `paper/` | Mã nguồn báo cáo LaTeX (`main.tex`, `sections/`, `figures/`, `references.bib`, PDF) |
| `tests/` | Kiểm thử chạy được trên máy |
| `docs/` | Tài liệu (mục lục ở `AGENTS.md`) |

## 2. Tên chuẩn
Dùng đúng các mã này ở notebook, kết quả và tài liệu, không tạo tên khác.

| Loại | Giá trị |
|---|---|
| Phương pháp | `sa_lstm`, `baselines`, `tpe_lstm`, `itransformer`, `walk_forward_lstm`, `hybrid_arima_gru` |
| Bộ biến | `fs01`…`fs06`; trong CSV của nhóm: `FS01_CU`…`FS06_WTI_CU` |
| Tỷ lệ chia | trong chữ: `80/20`; trong file và CSV: phần train `0.8`, `0.9`, `0.925`, `0.95` |
| Chiến lược | `expanding`, `rolling_756`, `recency_weighted`, `walk_forward_63` |
| Mục tiêu | `direct`, `residual` |
| Seed | `41`…`45` |

## 3. Đặt tên
1. Tên tiếng Anh, chữ thường, không dấu, không khoảng trắng.
2. Code, dữ liệu, notebook và mọi thứ trong `reports/`, `paper/`, `tests/`: `snake_case`. Trong `docs/`: `kebab-case`.
3. Notebook: `NN_<phương pháp hoặc việc>[_<bộ biến>].ipynb`, `NN` là số bước: 02 chuẩn bị dữ liệu, 03 EDA, 04 mô hình, 05 đánh giá.
4. Đặt tên theo nội dung, không theo người, mã task hay `final`, `v2`, `new`. Ngoại lệ: `v20`…`v25` là mã lần chạy của Khoa (`reports/module1_experiment_report.md` dẫn theo mã này).
5. Ngày trong tên: `YYYY-MM-DD`.
6. `docs/notes/` là kho tài liệu tự do của người dùng: giữ nguyên tên và cấu trúc; agent không cập nhật trừ khi được yêu cầu.
7. Giữ nguyên tên: `AGENTS.md`, `CLAUDE.md`, `README.md`, `SOURCES.csv`, tài liệu tải về trong `docs/references/`, file kết quả bên trong `reports/<phương pháp>/` và `reports/{eda,benchmark}/` (để đối chiếu với nhóm).
8. Bản `.md` chuyển từ file gốc lấy đúng tên file gốc.

## 4. Chép từ repo nhóm
- Chép nguyên byte, chỉ đổi tên. Mỗi file một dòng trong `reports/SOURCES.csv`: file, nguồn, commit, SHA-256, có sửa gì không.
- Chỉ sửa đường dẫn để chạy được, và chỉ với bài của Huy và kiểm thử; ghi rõ ở cột `change`.
- Không chép: trọng số `.keras`, scaler, loss từng seed, zip, ảnh `__results___files`, notebook nháp. Cần thì xem ở repo nhóm.
- Nhóm có commit mới: làm theo `docs/group-repo.md`.

## 5. Notebook và kết quả
- Notebook của Huy chạy trên Kaggle và trên máy; trên máy thì chạy từ thư mục của notebook.
- Notebook của bạn khác dùng đường dẫn Kaggle hoặc Colab; đọc output có sẵn, không chạy lại ở đây.
- Biểu đồ của thực nghiệm ở `reports/`.
