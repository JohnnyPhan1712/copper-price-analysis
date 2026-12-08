# Slide 20–22 (PP5 Hybrid ARIMA–GRU): nguồn dựng ảnh và tài liệu ôn

| File | Việc |
|---|---|
| `render_slides_21_22.py` | Dựng ảnh thân Slide 21–22 từ `reports/hybrid_arima_gru/*.csv` |
| `build_pdf.py` | Xuất bốn file `.md` bên dưới ra PDF có ảnh slide |
| `script_slides_20_22.md` | Lời thuyết trình |
| `script_short_slides_20_22.md` | Lời thuyết trình bản gọn |
| `script_mini_slides_20_22.md` | Lời thuyết trình bản siêu gọn |
| `study_guide.md` | Tài liệu ôn và ngữ cảnh cho chat |
| `slide20.png`, `slide21.png`, `slide22.png` | Ảnh slide chèn vào PDF |

## Chạy
```
pip install numpy pandas matplotlib pymupdf mistune
python reports/slides/hybrid_arima_gru/render_slides_21_22.py
python reports/slides/hybrid_arima_gru/build_pdf.py
```
Kết quả ở `build/` (không lên git). `build_pdf.py` cần Chrome, Chromium hoặc Edge; đặt `BROWSER_PATH` nếu không tự tìm thấy. Không có Segoe UI thì dùng DejaVu Sans, chữ sẽ khác bản Canva hiện tại.

## Cập nhật Canva (deck `DAHcMiyh71M`, chỉ khi người dùng bảo)
1. Chạy `render_slides_21_22.py`, xem `build/slide_21_body.png`, `build/slide_22_body.png`.
2. Tải ảnh lên, thay ảnh thân slide (1840×860, trái 40, trên 144). Canva tự phóng ảnh khi thay, phải đặt lại khung ảnh về trên 0, trái 0, 1840×860.
3. Cho xem trước rồi mới lưu. Xuất lại slide để thay `slide21.png`, `slide22.png`.

Slide 20 là thành phần Canva, không dựng bằng script.
