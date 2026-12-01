# Đọc repo nhóm

Repo nhóm nộp chung: `D:\Workspace\Projects\cooper_price_prediction_project` (remote `origin/main` trên GitHub).

## Quyền
- Chỉ đọc. Ngoại lệ duy nhất: file trong `huy task/` khi người dùng yêu cầu rõ; người dùng tự commit, push.
- Không commit, push, pull. Được `git fetch`. Xem bản mới bằng `git log --oneline <mốc>..origin/main`, `git show origin/main:<đường dẫn>`.

## Khi nào tự đọc
1. Đầu phiên có làm thực nghiệm, báo cáo hoặc slide: `fetch`, so với mốc ở `docs/progress.md`, báo 2–3 dòng ai đổi gì, có ảnh hưởng không.
2. Trước khi viết số: đọc `reports/benchmark/`; nếu nhóm đã đổi `group_benchmark_summary/` thì chép lại trước.
3. Trước khi thiết kế, sửa thực nghiệm: `reports/module1_experiment_report.md` và `notebooks/04_modeling/baselines/` (giao thức của Khoa).
4. Trước khi chép bài vào `huy task/`: so định dạng file kết quả với bảng tổng hợp nhóm để gộp được.
5. Câu hỏi kiến thức môn: `reports/slides/module1_defense_review.md`, `docs/references/lectures/`.

## Khi có commit mới
1. Liệt kê file đổi có trong `reports/SOURCES.csv` và file mới đáng lấy (mục 4 của `docs/conventions.md`).
2. Chép, cập nhật `SOURCES.csv`, sửa file phương pháp liên quan ở `docs/methods/`.
3. Cập nhật mốc commit ở `docs/progress.md`.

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
