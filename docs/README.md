# Tổng quan `docs/`

Bản đồ thư mục tài liệu của dự án. Cập nhật file này mỗi khi thêm/xóa/đổi tên thư mục hoặc file quan trọng trong `docs/`.

## Cấu trúc
```
docs/
├── README.md               # file này
├── in-progress.md          # việc đang làm (đọc đầu mỗi phiên)
├── decision.md             # quyết định, sửa lỗi (đọc đầu mỗi phiên)
├── project-is403.md        # thông tin môn, nhóm, khung báo cáo (đọc đầu mỗi phiên)
├── tasks/                  # mỗi task một file tNNN-*.md, danh sách ở tasks/README.md
├── notes/                  # kho của người dùng — agent chỉ đọc khi được nhắc, mục lục ở notes/index.md
├── rules/                  # quy tắc làm việc chi tiết cho agent (AGENTS.md trỏ tới)
├── base-paper/             # bài báo nền tảng: en/ (bản gốc), vi/ (bản dịch LaTeX — t001)
│   ├── en/
│   │   ├── journal.pone.0285631.pdf
│   │   ├── journal.pone.0285631.md   # bản .md đầy đủ + tóm tắt nhanh số liệu — đọc file này thay PDF
│   │   └── figures/            # fig01–fig14 trích từ bài báo
│   └── vi/                 # main.tex, main.pdf, figures/
├── report/                 # báo cáo đồ án IS403
│   ├── IS403R11_Nhom15.docx      # khung Word của thầy — chỉ cập nhật khi được yêu cầu
│   ├── front-matter.md     # bìa, phân công, tóm tắt
│   ├── chapter-1.md … chapter-5.md
│   ├── references.md
│   └── assets/             # ảnh chèn vào Word
├── lectures/               # bài giảng môn PTDLKD (Chương 1–6, PDF)
└── references/             # tài liệu tham khảo: đồ án mẫu (PM2.5, giá vàng IS403.P23)
```

## Đọc gì khi nào
| Cần | Mở |
|---|---|
| Biết đang làm gì | `in-progress.md` |
| Task và trạng thái | `tasks/README.md` |
| Quyết định, sửa lỗi đã ghi | `decision.md` |
| Thông tin môn, nhóm, khung báo cáo | `project-is403.md` |
| Khi nào đọc repo nhóm | `rules/group-repo.md` |
| Số liệu / nội dung bài báo | `base-paper/en/journal.pone.0285631.md` |
| Viết / cập nhật báo cáo | `rules/report.md`, `report/` |
| Đặt tên file | `rules/naming.md` |

## Ngoài `docs/`
- Repo nhóm (`D:\Workspace\Projects\cooper_price_prediction_project`) chỉ đọc, trừ `huy task/`: tài liệu Module1 của Khoa, `group_benchmark_summary/`, phần của từng thành viên. Cách đọc: `rules/group-repo.md`.
