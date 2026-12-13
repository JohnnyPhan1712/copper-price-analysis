# Báo cáo LaTeX đồ án IS403 (Nhóm 15 – IS403.R11)

Báo cáo trình bày theo chuẩn bài báo hội nghị **IEEE 2 cột (`IEEEtran`)**, tiếng Việt, biên dịch bằng **XeLaTeX + BibTeX** trên MiKTeX (hoặc Overleaf với trình biên dịch XeLaTeX).

## Cấu trúc thư mục
- `main.tex`: tệp gốc, tiêu đề, thông tin 5 tác giả, tóm tắt, từ khóa và ghép 6 mục.
- `sections/01_intro.tex` … `sections/06_conclusion.tex`: nội dung 6 mục của báo cáo.
- `figures/`: 9 hình chọn lọc từ `reports/eda/`, `reports/evaluation/grouped_comparison/figures/` và `reports/hybrid_arima_gru/`.
- `references.bib`: 21 tài liệu tham khảo chuẩn BibTeX (`IEEEtran.bst`).
- `main.pdf`: bản PDF hoàn chỉnh đã biên dịch (15 trang, 14 bảng). Số liệu bổ sung theo phản biện (khoảng trống ngày, bootstrap theo cửa sổ, số tham số) lấy từ `reports/evaluation/paper_checks/`.

## Biên dịch lại trên máy (Windows PowerShell + MiKTeX)
```powershell
cd paper
xelatex --disable-installer -interaction=nonstopmode main.tex
bibtex main
xelatex --disable-installer -interaction=nonstopmode main.tex
xelatex --disable-installer -interaction=nonstopmode main.tex
```

## Dùng trên Overleaf
Nén toàn bộ thư mục `paper/` (trừ các file tạm `.aux`, `.log`...) thành `.zip`, tải lên Overleaf và chọn **Menu → Compiler → XeLaTeX**.
