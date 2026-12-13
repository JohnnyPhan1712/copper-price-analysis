---
name: sync-group-repo
description: Kiểm tra commit mới và đồng bộ tệp từ repo nhóm cooper_price_prediction_project vào copper-price-analysis. Dùng đầu phiên làm thực nghiệm hoặc báo cáo, hoặc khi người dùng yêu cầu đối chiếu và chép bản cập nhật từ nhóm.
---

# Sync group repo

Repo nhóm nộp chung nằm tại `D:\Workspace\Projects\cooper_price_prediction_project` (remote `origin/main` trên GitHub).

## Quyền

- Chỉ đọc. Không chạy `git commit`, `git pull` hay `git push` trong repo nhóm.
- Ngoại lệ duy nhất: sửa tệp trong `huy task/` khi người dùng yêu cầu rõ; người dùng tự commit và push.
- Được chạy `git fetch` và đọc lịch sử bằng `git log --oneline <mốc>..origin/main` hoặc `git show origin/main:<đường dẫn>`.

## Khi nào chạy

1. Đầu phiên làm thực nghiệm, báo cáo hoặc slide: chạy `git fetch`, so với mốc commit ở `docs/agent/progress.md`, báo ngắn 2 đến 3 dòng ai đổi gì và có ảnh hưởng hay không.
2. Trước khi viết số liệu: đối chiếu `reports/benchmark/` và `reports/evaluation/grouped_comparison/`; nếu nhóm đổi `group_benchmark_summary/` thì đồng bộ trước.
3. Trước khi thiết kế hoặc sửa thực nghiệm: đọc `reports/module1_experiment_report.md` và `notebooks/04_modeling/baselines/`.
4. Trước khi chép bài vào `huy task/`: kiểm tra định dạng CSV đầu ra khớp với bảng tổng hợp nhóm.
5. Câu hỏi kiến thức môn học: tra `Module1/ON_TAP_BAO_VE_IS403.md` trong repo nhóm.

## Quy trình khi có commit mới

1. Liệt kê tệp thay đổi đang có trong `reports/SOURCES.csv` và tệp mới đáng chép theo luật bên dưới.
2. Chép nguyên byte theo bảng đối chiếu thư mục; giữ nguyên tên tệp kết quả trong `reports/<phương pháp>/` và `reports/{eda,benchmark}/`.
3. Không chép: trọng số `.keras`, tệp scaler (`scalers.npz`), log loss từng seed, tệp `.zip`, ảnh `__results___files`, notebook nháp. Khi cần thì xem trực tiếp ở repo nhóm.
4. Chỉ sửa đường dẫn để chạy cục bộ đối với notebook của Huy (`hybrid_arima_gru`) và tệp trong `tests/`; ghi rõ lý do ở cột `change` của `reports/SOURCES.csv`. Notebook của thành viên khác giữ nguyên byte và chỉ đọc output có sẵn.
5. Cập nhật `reports/SOURCES.csv` (`file`, `group_repo_source`, `group_commit`, `sha256`, `change`) và cập nhật đặc tả liên quan ở `docs/agent/methods/`.
6. Chạy `python tests/verify_repo.py` để xác nhận 100% SHA-256 khớp và không gãy liên kết.
7. Cập nhật mốc commit mới nhất vào `docs/agent/progress.md`.

## Đối chiếu thư mục

| Repo nhóm | Ở đây |
|---|---|
| `Module1/offical-notebooks/` | `notebooks/03_eda`, `notebooks/04_modeling/{sa_lstm,baselines}`, `notebooks/05_evaluation` |
| `Module1/old-notebooks/results/` (V20–V25) | `reports/sa_lstm/`, `reports/baselines/` |
| `TPE+LSTM/` | `tpe_lstm` |
| `Vi Task/` | `itransformer` |
| `quan task/` | `walk_forward_lstm`, `tests/` |
| `huy task/` | `hybrid_arima_gru` |
| `group_benchmark_summary/`, `Pineline/` | `reports/benchmark`, `reports/pipelines` |
| `doc/2512.16521v1.pdf` | `docs/inputs/base-paper/2512.16521v1.pdf` |
