# So sánh tách theo từng đề xuất (trả lời góp ý của thầy, 2026-12-01)

| File | Việc |
|---|---|
| `grouped_comparison_report.docx` | Báo cáo Word: 9 mục, 3 phụ lục, mỗi chỉ số một bảng |
| `load_predictions.py` | Gom dự báo từng ngày của 5 phương pháp, tính chỉ số bằng một công thức |
| `check_metrics.py` | Đối chiếu chỉ số với CSV của từng bạn, lệch thì dừng |
| `build_tables.py` | Tính bảng so sánh và kiểm định, ghi `tables/` |
| `build_figures.py` | Vẽ `figures/` từ `tables/` |
| `build_docx.py`, `docx_appendix.py`, `docx_helpers.py` | Dựng Word từ `tables/` và `figures/` |

## Chạy lại
```
pip install numpy pandas scipy statsmodels matplotlib python-docx
python check_metrics.py
python build_tables.py
python build_figures.py
python build_docx.py
```

## Lưu ý
- Kết quả iTransformer lấy theo commit `430d395`; `reports/benchmark/` của nhóm vẫn theo số cũ nên hai nơi lệch nhau ở iTransformer.
- Giá thật lấy từ bộ dữ liệu chính (bản float32 của một số bạn làm DA lệch ở 2 phiên giá không đổi). PP4 bỏ 2 phiên này khi tính DA, ở đây giữ như bốn bạn còn lại.
- DM-HAC: sai số tuyệt đối mỗi ngày, trung bình 5 seed, Newey–West. `reports/benchmark/group_significance_dm_tests_complete.csv` dùng dự báo gộp 5 seed nên số DM khác.
- Bảng Granger là phép tính mới theo đặc tả notebook V26.1, train đến 06/12/2023; không tái lập được p trên slide 5 cũ.
