"""Xuất script và tài liệu ôn (.md) ra PDF có ảnh slide; cách chạy: README.md cùng thư mục."""
import os
import re
import shutil
import subprocess
from pathlib import Path

import mistune

HERE = Path(__file__).resolve().parent
OUT = HERE / 'build'
OUT.mkdir(exist_ok=True)
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
NAMES = ('google-chrome', 'chromium', 'chromium-browser', 'chrome', 'msedge')
BROWSER = os.environ.get('BROWSER_PATH') or (EDGE if Path(EDGE).exists() else next(filter(None, map(shutil.which, NAMES)), None))
if not BROWSER:
    raise SystemExit('Không thấy Chrome/Chromium/Edge: cài rồi đặt biến BROWSER_PATH.')

# (nguồn .md, tên file trên Drive, cỡ chữ, tiêu đề)
DOCS = (('script_slides_20_22.md', '1-script-thuyet-trinh-slide-20-22', '11pt', 'Script thuyết trình Slide 20–22'),
        ('script_short_slides_20_22.md', '3-script-gon-slide-20-22', '11pt', 'Script gọn Slide 20–22'),
        ('script_mini_slides_20_22.md', '4-script-sieu-gon-slide-20-22', '11pt', 'Script siêu gọn Slide 20–22'),
        ('study_guide.md', '2-tai-lieu-on-va-ngu-canh', '10.5pt', 'Tài liệu ôn và ngữ cảnh'))
CSS = '''@page{size:A4;margin:16mm 14mm}body{font-family:"Segoe UI","Noto Sans","DejaVu Sans",sans-serif;font-size:%s;line-height:1.55;color:#142133}
h1{font-size:1.6em;color:#163a66;border-bottom:3px solid #d99b26;padding-bottom:6px}h2{font-size:1.3em;color:#163a66;margin-top:1.4em;break-after:avoid}
h3,h4{color:#3b4cca;break-after:avoid;margin-bottom:.4em}table{border-collapse:collapse;width:100%%;font-size:.82em;margin:.6em 0}
th,td{border:1px solid #cbd5e1;padding:4px 6px;text-align:left;vertical-align:top}th{background:#163a66;color:#fff}th code{background:none;color:#fff}tr{break-inside:avoid}
code{background:#f1f5f9;padding:0 3px;border-radius:3px;font-family:Consolas,monospace;font-size:.92em;overflow-wrap:anywhere}
blockquote{border-left:4px solid #d99b26;margin:.6em 0;padding:.1em 12px;background:#fffdf7}hr{border:0;border-top:1px solid #cbd5e1;margin:1.4em 0}
.cue{color:#a16a0c;background:#fffbeb;padding:1px 6px;border-radius:4px;break-after:avoid;font-weight:600}a{color:#1d4ed8;overflow-wrap:anywhere}'''
md = mistune.create_markdown(plugins=['table', 'url'])
for source, name, size, title in DOCS:
    body = md((HERE / source).read_text(encoding='utf8'))
    body = re.sub(r'<p><strong>(\[.*?\])</strong></p>', r'<p class="cue">\1</p>', body)
    if source.startswith('script_'):
        # Ảnh slide nằm trong thead để lặp lại ở đầu mỗi trang của slide đó (Chrome chỉ lặp khi thead < 25% trang).
        body, n = re.subn(r'<h2>(Slide (2\d)\..*?)</h2>(.*?)(?=<hr)', r'<table class="sl"><thead><tr><td><img src="slide\2.png" alt="Slide \2"></td></tr></thead><tbody><tr><td><h2>\1</h2>\3</td></tr></tbody></table>', body, flags=re.S)
        extra = '@page{size:110mm 250mm;margin:4mm}table.sl{font-size:1em;break-before:page;margin:0}table.sl td{border:0;padding:0}table.sl tr{break-inside:auto}table.sl thead{display:table-header-group;break-inside:avoid}img{width:100%;display:block;border:1px solid #cbd5e1}h2{margin-top:.4em}table.sl+hr{display:none}table.sl thead td{padding-bottom:2mm}table.sl p{break-inside:avoid}hr+h2{break-before:page}'
    else:
        body, n = re.subn(r'(<h3>Slide (2\d): .*?</h3>)', r'\1<img src="slide\2.png" alt="Slide \2">', body)
        extra = 'img{width:100%;border:1px solid #cbd5e1;break-inside:avoid}'
    assert n == 3, n
    html = HERE / f'.{name}.html'
    pdf = OUT / f'{name}.pdf'
    html.write_text(f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>{title}</title><style>{CSS % size}{extra}</style><body>{body}</body></html>', encoding='utf8')
    try:
        subprocess.run([BROWSER, '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer', f'--print-to-pdf={pdf}', html.as_uri()], check=True, capture_output=True, timeout=120)
    finally:
        html.unlink()
    print(pdf.name, pdf.stat().st_size)
