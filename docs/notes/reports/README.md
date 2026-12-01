# Báo cáo từ template Word

```
docs/notes/reports/
├── <template>.docx       # template của người dùng — sửa thẳng file này
├── assets/               # ảnh, phương tiện để chèn vào Word
├── 01-front-matter.md    # bìa, phân công, tóm tắt
├── 02-chapter-1.md … 06-chapter-5.md
├── 07-references.md
└── README.md             # file này, không đánh số để nằm cuối
```

Template đã định sẵn phông, cỡ chữ, bảng, bìa, ảnh mờ, chú thích ảnh/bảng, mục lục — giữ nguyên định dạng, chỉ thay đề mục và nội dung. Thao tác .docx bằng skill/công cụ xử lý Word có sẵn (Claude Code: skill `docx`).

## Lần đầu / khi đề cương thay đổi
1. Đọc template: liệt kê style có sẵn (Heading 1-3, Caption, style bảng…) và khung đề mục mẫu.
2. Hỏi đủ thông tin: tên đề tài, số chương, đề mục từng chương, có phụ lục không. Thiếu thì hỏi tiếp, không bịa.
3. Đề xuất khung đề mục mới, chờ đồng ý.
4. Sửa thẳng file template: thay khung đề mục bằng đề mục mới dùng đúng style Heading của template để mục lục tự cập nhật. Chưa đổ nội dung chi tiết.
5. Tạo hoặc đổi các file `NN-<tên>.md` khớp khung đó, đánh số theo thứ tự trong Word.

## Viết nội dung .md
- Mọi con số lấy từ file kết quả trong `reports/` ở gốc dự án (không phải thư mục này); ghi nguồn ngay dưới bảng bằng `<!-- nguồn: reports/... -->`. Tóm tắt từng phương pháp ở `docs/methods/`.
- Chỉ nội dung, không định dạng trình bày (phông, cỡ chữ do Word lo).
- Heading `#`/`##`/`###` khớp đúng đề mục trong Word.
- Ảnh: `![Hình 1.1: chú thích](assets/image-name.png)` — file phải có trong `docs/notes/reports/assets/`; thiếu thì hỏi.
- Bảng: tiêu đề `Bảng 1.1: …` ngay trên bảng markdown.
- Trích dẫn `[1]`, `[2]`… khớp thứ tự trong `07-references.md`.

## Cập nhật .docx (chỉ khi người dùng yêu cầu)
Commit git trước khi sửa Word để quay lại được.

Word chỉ giữ khung sườn tới khi người dùng bảo cập nhật. Khi đó:
1. Đổ nội dung từ các .md vào đúng đề mục, dùng style của template (Normal, Caption, style bảng).
2. Chèn ảnh từ `docs/notes/reports/assets/` kèm chú thích theo cách template quy định.
3. Nhắc người dùng mở Word cập nhật mục lục (References → Update Table) nếu cần.
