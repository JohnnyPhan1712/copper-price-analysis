"""Dựng ảnh thân Slide 21-22 (PP5 Hybrid ARIMA-GRU) từ CSV; cách chạy: README.md cùng thư mục."""
import os
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pymupdf

ROOT = str(Path(__file__).resolve().parents[2] / 'hybrid_arima_gru')
HERE = str(Path(__file__).resolve().parent / 'build')
os.makedirs(HERE, exist_ok=True)

# Canva đang dùng bản dựng bằng Segoe UI (Windows); máy khác dùng DejaVu Sans có sẵn trong matplotlib.
WINDOWS_FONTS = Path(r'C:\Windows\Fonts')
if (WINDOWS_FONTS / 'segoeui.ttf').exists() and not os.environ.get('NO_SEGOE'):
    FONTS, REGULAR, BOLD, ITALIC, FAMILY = str(WINDOWS_FONTS), 'segoeui.ttf', 'segoeuib.ttf', 'segoeuii.ttf', 'Segoe UI'
else:
    FONTS = str(Path(matplotlib.get_data_path()) / 'fonts' / 'ttf')
    REGULAR, BOLD, ITALIC, FAMILY = 'DejaVuSans.ttf', 'DejaVuSans-Bold.ttf', 'DejaVuSans-Oblique.ttf', 'DejaVu Sans'

# Load source data
df_seed = pd.read_csv(os.path.join(ROOT, 'results_by_seed.csv'))
df_seed['MSE'] = df_seed['RMSE'] ** 2
df_res = pd.read_csv(os.path.join(ROOT, 'results.csv'))
df_pred = pd.read_csv(os.path.join(ROOT, 'predictions_FS01_CU_0.9_expanding.csv'))
df_pred['Date'] = pd.to_datetime(df_pred['Date'])
df_schemes = pd.read_csv(os.path.join(ROOT, 'schemes_90_10.csv'))

def fmt_vi(val, dec=6, sign=False):
    s = f'{val:+.{dec}f}' if sign else f'{val:.{dec}f}'
    return s.replace('-', '−').replace('.', ',')

s90 = df_seed[df_seed['Split'] == '0.9/0.1']
r90 = df_res[df_res['Split'] == '0.9/0.1']

def dm_counts(df_r, model, scheme=None, fs=None):
    sub = df_r[df_r['Mô hình'] == model]
    if scheme is not None:
        sub = sub[sub['Scheme'] == scheme]
    if fs is not None:
        sub = sub[sub['FS'] == fs]
    w = int(sub['Thắng p<0.05 L1'].sum())
    l = int(sub['Thua p<0.05 L1'].sum())
    n = int(sub['Số seed'].sum())
    return w, l, n

w_he_all, l_he_all, n_he_all = dm_counts(df_res, 'Hybrid ARIMA-GRU', 'expanding')
w_wf_all, l_wf_all, n_wf_all = dm_counts(df_res, 'Hybrid ARIMA-GRU', 'walk_forward_63')
assert (w_he_all, l_he_all, n_he_all) == (0, 55, 120), (w_he_all, l_he_all, n_he_all)
assert (w_wf_all, l_wf_all, n_wf_all) == (0, 93, 120), (w_wf_all, l_wf_all, n_wf_all)

abs_specs = [
    ('Naive / ARIMA(0,1,0)', s90['Mô hình'] == 'Naive', 'Mốc chuẩn', 'row-naive'),
    ('Hybrid Holdout — FS01', (s90['Mô hình'] == 'Hybrid ARIMA-GRU') & (s90['Scheme'] == 'expanding') & (s90['FS'] == 'FS01_CU'),
     f'{dm_counts(r90, "Hybrid ARIMA-GRU", "expanding", "FS01_CU")[0]}W / {dm_counts(r90, "Hybrid ARIMA-GRU", "expanding", "FS01_CU")[1]}L (5 seed)', 'row-best'),
    ('Hybrid Holdout — TB 6 FS', (s90['Mô hình'] == 'Hybrid ARIMA-GRU') & (s90['Scheme'] == 'expanding'),
     f'{dm_counts(r90, "Hybrid ARIMA-GRU", "expanding")[0]}W / {dm_counts(r90, "Hybrid ARIMA-GRU", "expanding")[1]}L (30 lượt)', ''),
    ('Hybrid WF-63 — FS01', (s90['Mô hình'] == 'Hybrid ARIMA-GRU') & (s90['Scheme'] == 'walk_forward_63') & (s90['FS'] == 'FS01_CU'),
     f'{dm_counts(r90, "Hybrid ARIMA-GRU", "walk_forward_63", "FS01_CU")[0]}W / {dm_counts(r90, "Hybrid ARIMA-GRU", "walk_forward_63", "FS01_CU")[1]}L (5 seed)', 'row-best'),
    ('Hybrid WF-63 — TB 6 FS', (s90['Mô hình'] == 'Hybrid ARIMA-GRU') & (s90['Scheme'] == 'walk_forward_63'),
     f'{dm_counts(r90, "Hybrid ARIMA-GRU", "walk_forward_63")[0]}W / {dm_counts(r90, "Hybrid ARIMA-GRU", "walk_forward_63")[1]}L (30 lượt)', ''),
    ('GRU Direct (Holdout, TB 6 FS)', (s90['Mô hình'] == 'GRU Direct') & (s90['Scheme'] == 'expanding'),
     f'{dm_counts(r90, "GRU Direct", "expanding")[0]}W / {dm_counts(r90, "GRU Direct", "expanding")[1]}L (30 lượt)', 'row-bad'),
]


arch = pymupdf.Archive(FONTS)
BASE_CSS = '''
@font-face { font-family: sg; src: url(%s); }
@font-face { font-family: sg; font-weight: bold; src: url(%s); }
@font-face { font-family: sg; font-style: italic; src: url(%s); }
* { font-family: sg; box-sizing: border-box; }
body { margin: 0; color: #142133; }
p { margin: 0 0 6px 0; }
table { border-collapse: collapse; width: 100%%; }
th, td { border: 1.2px solid #cbd5e1; padding: 9px 10px; text-align: center; }
th { background-color: #163a66; color: #ffffff; font-weight: bold; }
td.l { text-align: left; padding-left: 14px; }
tr.row-alt td { background-color: #f4f7fc; }
tr.row-naive td { background-color: #fffbeb; }
tr.row-best td { background-color: #eef4ff; }
tr.row-bad td { background-color: #fef2f2; color: #991b1b; }
td.good { color: #15803d; font-weight: bold; }
td.warn { color: #b91c1c; font-weight: bold; }
''' % (REGULAR, BOLD, ITALIC)

def rgb(h):
    return tuple(int(h[i:i+2], 16) / 255 for i in (1, 3, 5))

plt.rcParams['font.family'] = FAMILY
plt.rcParams['axes.edgecolor'] = '#cbd5e1'
plt.rcParams['axes.linewidth'] = 1.0


W, H = 1840, 860


def box(pg, r, html, low=0.6):
    spare, sc = pg.insert_htmlbox(pymupdf.Rect(*r), html, css=BASE_CSS + 'table.big td, table.big th { padding: 18px 10px; }', archive=arch, scale_low=low)
    assert spare >= 0, (r, spare, sc)
    return round(sc, 3)


def frame(pg, r, line, fill, w=1.6, rad=0.04):
    pg.draw_rect(pymupdf.Rect(*r), color=rgb(line), fill=rgb(fill), width=w, radius=rad)


def new():
    d = pymupdf.open()
    p = d.new_page(width=W, height=H)
    p.draw_rect(p.rect, color=None, fill=(1, 1, 1))
    return d, p


def message(pg, html):
    frame(pg, (8, 736, W-8, 812), '#d99b26', '#fffdf7', 2.0, 0.08)
    pg.draw_rect(pymupdf.Rect(18, 748, 28, 800), color=rgb('#d99b26'), fill=rgb('#d99b26'))
    return box(pg, (44, 752, W-24, 810), f'<div style="font-size:27px;line-height:1.3;"><span style="color:#a16a0c;"><b>THÔNG ĐIỆP CHÍNH:</b></span> {html}</div>')


def foot(pg, html):
    box(pg, (12, 824, W-12, 858), f'<div style="font-size:20px;color:#64748b;">{html}</div>')


def improved(scheme):
    sub = df_seed[df_seed['Scheme'] == scheme]
    k = ['Split', 'FS', 'Seed']
    a = sub[sub['Mô hình'] == 'Hybrid ARIMA-GRU'].set_index(k)['MAE']
    b = sub[sub['Mô hình'] == 'GRU Direct'].set_index(k)['MAE']
    d = a - b
    return d.mean(), int((d < 0).sum()), len(d)


he, wf = improved('expanding'), improved('walk_forward_63')
assert he[1:] == wf[1:] == (120, 120), (he, wf)


def slide21():
    d, pg = new()

    def card(x0, x1, name, v):
        frame(pg, (x0, 8, x1, 146), '#15803d', '#f0f9f4', 2.0)
        box(pg, (x0+16, 16, x1-16, 146),
            f'<div style="text-align:center;"><p style="font-size:24px;margin:0;color:#334155;"><b>{name}</b></p>'
            f'<p style="font-size:44px;margin:0;color:#15803d;"><b>ΔMAE {fmt_vi(v[0],3,sign=True)} USD/lb</b></p>'
            f'<p style="font-size:22px;margin:0;color:#334155;">MAE thấp hơn GRU Direct ở <b>{v[1]}/{v[2]}</b> cặp</p></div>')
    card(8, 912, 'Holdout Expanding', he)
    card(928, W-8, 'Walk-Forward 63', wf)
    rows = ''
    for name, cond, dm, cls in abs_specs:
        g = s90[cond]
        da = fmt_vi(g['DA (%)'].mean(), 2) if g['DA (%)'].notna().any() else '—'
        name = name.replace('Naive / ARIMA(0,1,0)', 'Naive (= ARIMA ở Holdout)')
        rows += (f'<tr class="{cls}"><td class="l"><b>{name}</b></td><td><b>{fmt_vi(g["MAE"].mean(),5)}</b></td>'
                 f'<td>{fmt_vi(g["R2"].mean(),4)}</td><td>{da}</td><td>{dm}</td></tr>')
    sc = box(pg, (8, 162, W-8, 728),
             '<div style="font-size:23px;color:#163a66;margin-bottom:8px;"><b>Mốc chính 90/10</b>: 271 phiên kiểm tra, trung bình 5 seed</div>'
             f'<table class="big" style="font-size:26px;"><tr><th style="width:38%;">Mô hình</th><th style="width:15%;">MAE (USD/lb)</th>'
             f'<th style="width:13%;">R²</th><th style="width:13%;">DA (%)</th><th style="width:21%;">DM-HAC so với Naive</th></tr>{rows}</table>')
    sm = message(pg, '<b>Giảm mạnh sai số so với GRU Direct, nhưng chưa thắng Naive có ý nghĩa</b> (0/120 lượt ở mỗi giao thức).')
    foot(pg, '120 cặp = 6 bộ biến × 4 mốc chia × 5 seed · W: thắng, L: thua Naive có ý nghĩa (DM-HAC, p &lt; 0,05) · 4 tập kiểm tra lồng nhau')
    pg.get_pixmap(matrix=pymupdf.Matrix(2, 2)).save(os.path.join(HERE, 'slide_21_body.png'))
    print(21, sc, sm)
    d.close()


def charts():
    hm = df_pred[[f'Hybrid_s{s}' for s in range(41, 46)]].mean(axis=1)
    dm = df_pred[[f'GRU Direct_s{s}' for s in range(41, 46)]].mean(axis=1)

    def style(ax):
        ax.grid(True, axis='y', ls='--', alpha=0.35, color='#94a3b8')
        for s in ('top', 'right'):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=13, colors='#334155')

    def save(fig, name):
        fig.tight_layout(pad=0.6)
        p = os.path.join(HERE, name)
        fig.savefig(p)
        plt.close(fig)
        return p

    fig, ax = plt.subplots(figsize=(9.0, 5.35), dpi=240)
    ax.plot(df_pred['Date'], df_pred['Actual'], color='#0f172a', lw=1.8, label='Giá thực tế', zorder=3)
    ax.plot(df_pred['Date'], hm, color='#1d4ed8', lw=1.5, label='Hybrid ARIMA–GRU', zorder=4)
    ax.plot(df_pred['Date'], dm, color='#d97706', lw=1.8, label='GRU Direct', zorder=2)
    ax.set_title('Giá thực tế và dự báo: FS01, 90/10, Holdout Expanding', fontsize=15, fontweight='bold', color='#163a66', pad=10)
    ax.set_ylabel('USD/lb', fontsize=13)
    style(ax)
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%m/%Y'))
    ax.yaxis.set_major_formatter(lambda v, _: f'{v:.2f}'.replace('.', ','))
    ax.legend(loc='upper left', fontsize=12.5, facecolor='#ffffff', edgecolor='#cbd5e1')
    a = save(fig, 'c_line.png')

    fs = ['FS01_CU', 'FS02_PAPER_CU', 'FS03_PAPER_EXO', 'FS04_METALS_CU', 'FS05_METALS_EXO', 'FS06_WTI_CU']

    def val(sch):
        s = r90[(r90['Scheme'] == sch) & (r90['Mô hình'] == 'Hybrid ARIMA-GRU')].set_index('FS')['ΔMAE vs Naive (%)']
        return [s[f] for f in fs]
    h, w = val('expanding'), val('walk_forward_63')
    assert min(h) == h[0] and min(w) == w[0] and max(h) == h[2] and max(w) == w[2]
    fig, ax = plt.subplots(figsize=(9.0, 5.35), dpi=240)
    x = np.arange(6)
    for off, v, c, l in ((-.2, h, '#163a66', 'Holdout Expanding'), (.2, w, '#d99b26', 'Walk-Forward 63')):
        for b in ax.bar(x+off, v, .38, color=c, label=l, zorder=3):
            ax.text(b.get_x()+b.get_width()/2, b.get_height()+.35, f'+{b.get_height():.2f}'.replace('.', ','), ha='center', fontsize=11.5, fontweight='bold', color='#1e293b')
    ax.set_xticks(x)
    ax.set_xticklabels([f[:4] for f in fs], fontweight='bold')
    ax.set_ylim(0, max(w)*1.15)
    ax.set_ylabel('% cao hơn Naive', fontsize=13)
    style(ax)
    ax.set_title('MAE cao hơn Naive bao nhiêu % (90/10, thấp hơn là tốt)', fontsize=15, fontweight='bold', color='#163a66', pad=10)
    ax.legend(loc='upper right', fontsize=12.5, facecolor='#ffffff', edgecolor='#cbd5e1')
    return a, save(fig, 'c_bar.png')


def slide22(a, b):
    m = {s: fmt_vi(df_schemes[f'Hybrid ARIMA-GRU | {s}'].mean(), 2, sign=True) + '%' for s in ('expanding', 'recency_weighted', 'walk_forward_63', 'rolling_756')}
    print(m)
    d, pg = new()
    for x0, x1, f in ((8, 912, a), (928, W-8, b)):
        frame(pg, (x0, 8, x1, 548), '#cbd5e1', '#ffffff', 1.5, 0.02)
        pg.insert_image(pymupdf.Rect(x0+8, 14, x1-8, 542), filename=f, keep_proportion=True)
    cards = [('① Bộ biến (90/10)', '<b>FS01 thấp nhất, FS03 kém nhất</b> ở cả hai giao thức'),
             ('② Holdout và WF-63', 'WF-63 thấp hơn ở 80/20, cao hơn ở 90/10; <b>chưa đủ bằng chứng khác nhau</b>'),
             ('③ TB 6 FS so với Naive (90/10)', f'Expanding <b>{m["expanding"]}</b> · Recency <b>{m["recency_weighted"]}</b><br>WF-63 <b>{m["walk_forward_63"]}</b> · Rolling <b>{m["rolling_756"]}</b>')]
    scs = []
    for i, (t, s) in enumerate(cards):
        x0 = 8 + i*613
        x1 = x0 + 598
        frame(pg, (x0, 564, x1, 722), '#3b4cca', '#f3f4fc', 1.8)
        scs.append(box(pg, (x0+20, 576, x1-20, 720), f'<p style="font-size:26px;color:#3b4cca;margin:0 0 12px 0;"><b>{t}</b></p><p style="font-size:26px;line-height:1.4;margin:0;">{s}</p>'))
    sm = message(pg, '<b>FS01 thấp nhất trong 6 bộ biến; Expanding có trung bình 6 bộ thấp nhất</b> (90/10).')
    foot(pg, 'Đường dự báo là trung bình 5 seed')
    pg.get_pixmap(matrix=pymupdf.Matrix(2, 2)).save(os.path.join(HERE, 'slide_22_body.png'))
    print(22, scs, sm)
    d.close()


def preview(n, title):
    d = pymupdf.open()
    p = d.new_page(width=1920, height=1080)
    p.draw_rect(p.rect, color=None, fill=(1, 1, 1))
    for r, c in (((0, 0, 1920, 8), '#d99b26'), ((0, 19, 1920, 111), '#163a66'), ((0, 127, 1920, 135), '#d99b26'), ((0, 1017, 1920, 1080), '#0b1f3a')):
        p.draw_rect(pymupdf.Rect(*r), color=None, fill=rgb(c))
    box(p, (67, 34, 1857, 106), f'<div style="font-size:40px;color:#ffffff;"><b>{title}</b></div>')
    p.insert_image(pymupdf.Rect(40, 144, 1880, 1004), filename=os.path.join(HERE, f'slide_{n}_body.png'))
    for r, al, t in (((60, 1030, 694, 1070), 'left', 'Phần IV · Hybrid ARIMA–GRU'), ((641, 1030, 1279, 1070), 'center', 'IS403.R11 · Nhóm 15 – Dự báo giá đồng'), ((1642, 1030, 1858, 1070), 'right', f'{n}/30')):
        box(p, r, f'<div style="font-size:21px;color:#ffffff;text-align:{al};">{t}</div>')
    p.get_pixmap(matrix=pymupdf.Matrix(0.8, 0.8)).save(os.path.join(HERE, f'xem_truoc_slide_{n}.png'))
    d.close()


slide21()
slide22(*charts())
preview(21, 'Hybrid ARIMA–GRU so với GRU Direct và Naive')
preview(22, 'Hybrid ARIMA–GRU: ảnh hưởng 6 bộ đặc trưng &amp; chiến lược huấn luyện')
