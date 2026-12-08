"""Hàm dựng Word dùng chung: chữ, bảng, hình, định dạng số kiểu Việt."""
from collections.abc import Callable, Sequence
from pathlib import Path

import pandas as pd
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Arial"
HEADER_FILL, GOOD_FILL, BAD_FILL, NOTE_FILL = "1F3A5F", "DCE9F8", "FBE1E0", "F3F5F8"
PAGE_WIDTH_CM = 17.0


def vi(x: float, digits: int = 5, sign: bool = False) -> str:
    if pd.isna(x):
        return "—"
    text = f"{x:{'+' if sign else ''}.{digits}f}"
    if float(text) == 0:
        text = text.lstrip("+-")
    return text.replace(".", ",").replace("-", "−")


def pval(p: float) -> str:
    return "< 0,0001" if p < 1e-4 else vi(p, 4)


def set_cell_fill(cell, color: str) -> None:
    shd = OxmlElement("w:shd")
    for k, v in (("w:val", "clear"), ("w:color", "auto"), ("w:fill", color)):
        shd.set(qn(k), v)
    cell._tc.get_or_add_tcPr().append(shd)


def _set_font(style, size: float, bold: bool = False, color: str | None = None) -> None:
    style.font.name, style.font.size, style.font.bold = FONT, Pt(size), bold
    fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        fonts.set(qn(attr), FONT)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        fonts.attrib.pop(qn(attr), None)
    if color:
        style.font.color.rgb = RGBColor.from_string(color)


class Report:
    """Một file Word với số thứ tự bảng và hình tự tăng."""

    def __init__(self) -> None:
        self.doc = Document()
        s = self.doc.sections[0]
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2)
        styles = self.doc.styles
        _set_font(styles["Normal"], 11)
        styles["Normal"].paragraph_format.space_after = Pt(6)
        for name, size, before in (("Title", 22, 0), ("Heading 1", 16, 18), ("Heading 2", 13, 14), ("Heading 3", 11, 10)):
            _set_font(styles[name], size, True, HEADER_FILL)
            styles[name].paragraph_format.space_before = Pt(before)
            styles[name].paragraph_format.space_after = Pt(6)
            styles[name].paragraph_format.keep_with_next = True
        _set_font(styles["Caption"], 9.5, True, "444444")
        styles["Caption"].paragraph_format.keep_with_next = True
        styles["Caption"].paragraph_format.space_before = Pt(8)
        styles["Caption"].paragraph_format.space_after = Pt(4)
        self.n_table = self.n_figure = 0
        self._page_number(s)

    @staticmethod
    def _page_number(section) -> None:
        p = section.footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
            el = OxmlElement("w:fldChar" if kind else "w:instrText")
            if kind:
                el.set(qn("w:fldCharType"), kind)
            else:
                el.text = text
            run._r.append(el)

    def heading(self, text: str, level: int = 1, new_page: bool = False) -> None:
        p = self.doc.add_heading(text, level)
        p.paragraph_format.page_break_before = new_page

    def _rich(self, p, text: str, size: float | None = None) -> None:
        """Chữ giữa ** ** in đậm."""
        for i, part in enumerate(text.replace("`", "").split("**")):
            run = p.add_run(part)
            run.bold = True if i % 2 else None
            if size:
                run.font.size = Pt(size)

    def para(self, text: str, size: float | None = None) -> None:
        self._rich(self.doc.add_paragraph(), text, size)

    def bullets(self, items: Sequence[str]) -> None:
        for item in items:
            p = self.doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(3)
            self._rich(p, item)

    def box(self, title: str, text: str) -> None:
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        set_cell_fill(cell, NOTE_FILL)
        cell.width = Cm(PAGE_WIDTH_CM)
        self._rich(cell.paragraphs[0], f"**{title}** {text}")
        self._after_table()

    def _after_table(self) -> None:
        p = self.doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = Pt(6)

    def figure(self, path: Path, caption: str, width_cm: float = 16) -> None:
        self.n_figure += 1
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        shape = p.add_run().add_picture(str(path), width=Cm(width_cm))
        shape._inline.docPr.set("descr", caption)
        c = self.doc.add_paragraph(f"Hình {self.n_figure}. {caption}", style="Caption")
        c.paragraph_format.keep_with_next = False
        c.paragraph_format.space_before = Pt(2)

    def table(self, caption: str, header: Sequence[str], rows: Sequence[Sequence[str]], widths: Sequence[float],
              fill: Callable[[int, int], str | None] | None = None, bold: Callable[[int, int], bool] | None = None,
              left_cols: int = 1, size: float = 8.5) -> None:
        if len(header) != len(widths) or any(len(r) != len(header) for r in rows):
            raise ValueError(f"Bảng lệch cột: {caption}")
        self.n_table += 1
        self.doc.add_paragraph(f"Bảng {self.n_table}. {caption}", style="Caption")
        scale = PAGE_WIDTH_CM / sum(widths)
        t = self.doc.add_table(rows=1 + len(rows), cols=len(header))
        t.style, t.alignment, t.autofit = "Table Grid", WD_TABLE_ALIGNMENT.CENTER, False
        for i, row in enumerate([header, *rows]):
            tr = t.rows[i]._tr.get_or_add_trPr()
            tr.append(OxmlElement("w:cantSplit"))
            if i == 0:
                tr.append(OxmlElement("w:tblHeader"))
            for j, text in enumerate(row):
                cell = t.rows[i].cells[j]
                cell.width = Cm(widths[j] * scale)
                p = cell.paragraphs[0]
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.keep_with_next = i < len(rows) and (len(rows) <= 18 or i < 3)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j < left_cols else WD_ALIGN_PARAGRAPH.CENTER
                self._rich(p, str(text), size)
                if i == 0:
                    set_cell_fill(cell, HEADER_FILL)
                    for run in p.runs:
                        run.bold, run.font.color.rgb = True, RGBColor(255, 255, 255)
                else:
                    if fill and (color := fill(i - 1, j)):
                        set_cell_fill(cell, color)
                    if bold and bold(i - 1, j):
                        for run in p.runs:
                            run.bold = True
        self._after_table()

    def save(self, path: Path) -> None:
        self.doc.save(str(path))
