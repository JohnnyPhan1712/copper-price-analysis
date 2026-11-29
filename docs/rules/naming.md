# Quy ước đặt tên

Áp dụng cho mọi file và thư mục do agent tạo. Nội dung bên trong file vẫn viết tiếng Việt.

1. **Tên bằng tiếng Anh**, chữ thường, không dấu, không khoảng trắng.
2. **Code, dữ liệu, notebook: `snake_case`.** Ví dụ: `clean_data.py`, `sales_2026.csv`, `data/raw/`. Python bắt buộc snake_case để `import` được.
3. **Tài liệu Markdown và thư mục trong `docs/`: `kebab-case`.** Ví dụ: `docs/project-is403.md`, `docs/rules/memory-cleanup.md`.
4. **Notebook đánh số theo bước CRISP-DM:** `00_business_understanding`, `01_data_understanding`, `02_data_preparation`, `03_eda`, `04_modeling`, `05_evaluation`...
5. **Bản .md chuyển từ một file gốc** (ví dụ PDF → .md) lấy đúng tên file gốc: `journal.pone.0285631.pdf` → `journal.pone.0285631.md`.
6. **Ngoại lệ giữ nguyên:** `AGENTS.md`, `CLAUDE.md`, `README.md` (viết hoa theo thông lệ); file/thư mục người dùng tự thêm, không đổi tên.
7. **Tên theo nghĩa, không theo phiên bản:** không dùng `final`, `v2`, `moi`. Bản cũ chuyển vào `docs/archived/<tên>/`, không xóa.
8. **Ngày tháng trong tên file:** `YYYY-MM-DD` (ví dụ `data/raw/2026-11-10.jsonl`).

Phân biệt: `docs/report/` là báo cáo Word (template, chương, ảnh chèn vào Word ở `docs/report/assets/`); biểu đồ xuất từ notebook để ở chỗ khác (ví dụ `reports/figures/`).
