# So sánh toàn nhóm

Nguồn: `reports/benchmark/group_benchmark_report.md` (nhóm ghi cập nhật tới commit `35a1f6d`) và các CSV cùng thư mục.

## Kết luận dùng được
1. Residual tốt hơn Direct ở mọi phương pháp: 43/43 cặp DM có p = 0.0000. Ở 90/10, MAE trung bình qua các FS của từng mô hình: Residual 0.077–0.084, Direct 0.291–1.465.
2. Nhánh Residual chênh nhau rất ít quanh Naive (90/10: Naive 0.0771 theo `reports/walk_forward_lstm/rolling_expanding_summary_report.md`; tốt nhất 0.07695). Không viết "thắng" khi DM không có ý nghĩa.
3. FS01 (chỉ Copper) thấp hơn có ý nghĩa so với FS02–FS05, hòa FS06 (Wilcoxon, Holm).
4. Wilcoxon 7×7: PP4 Expanding hạng 1 (4W/2T/0L), PP3 hạng 2 (2W/4T/0L), PP5 hạng 6–7 (0W/3T/3L).
5. Expanding thấp hơn có ý nghĩa so với Recency và Rolling 756 ở 90/10.

## Cảnh báo khi trình bày
- Số seed và giao thức không đều: PP1 phần lớn 1 seed, các PP khác chủ yếu 5 seed; PP4 train lại mỗi 40 phiên, PP1 và PP5 mỗi 63.
- Xếp hạng theo "Best FS" chọn FS tốt nhất trên test; luôn kèm trung bình qua 6 FS.
- Bốn tập test lồng nhau.

## Hình
Biểu đồ `fig16`–`fig19` trong `reports/benchmark/`; sơ đồ 8 pipeline trong `reports/pipelines/`.
