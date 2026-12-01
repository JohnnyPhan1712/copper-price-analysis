import pymupdf, re
import pandas as pd
S = r'C:/Users/huyph/AppData/Local/Temp/claude/bc61e75ef8e4a0d2/0241e124-541f-4dd9-a4d6-6afce8444423/scratchpad/pdf/'
ROOT = 'D:/Workspace/Projects/copper-price-analysis/'
R = ROOT + 'reports/'
F = r'C:/Windows/Fonts'
arch = pymupdf.Archive(F)
CSS = '''@font-face{font-family:sg;src:url(segoeui.ttf);}@font-face{font-family:sg;font-weight:bold;src:url(segoeuib.ttf);}
*{font-family:sg;} body{margin:0;color:#142133;} p{margin:0 0 5px 0;} b{font-weight:bold;}
table{border-collapse:collapse;width:100%;} td,th{border:1px solid #c9d3df;padding:5px 8px;text-align:center;} th{background-color:#163a66;color:#ffffff;font-weight:bold;} td.l{text-align:left;}'''
d = pymupdf.open(S + 'copy.pdf')
src = pymupdf.open(S + 'copy.pdf')
fb, fr = pymupdf.Font(fontfile=F + '/segoeuib.ttf'), pymupdf.Font(fontfile=F + '/segoeui.ttf')


def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def wipe(pg, rects):
    for r in rects:
        r = pymupdf.Rect(r); pg.add_redact_annot(pymupdf.Rect(r.x0, r.y0 + r.height * .3, r.x1, r.y1 - r.height * .3), fill=False)
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)


def lines(pg): return [(''.join(s['text'] for s in l['spans']), pymupdf.Rect(l['bbox']), l['spans'][0]) for b in pg.get_text('dict')['blocks'] for l in b.get('lines', [])]


def put(pg, xy, t, size, color, bold=False, align='l'):
    f = fb if bold else fr; w = f.text_length(t, size)
    x = xy[0] - (w if align == 'r' else w / 2 if align == 'c' else 0)
    tw = pymupdf.TextWriter(pg.rect); tw.append((x, xy[1]), t, font=f, fontsize=size); tw.write_text(pg, color=rgb(color))


def swap(pg, old, new, align='l', pre=False, size=None, bold=None):
    m = [x for x in lines(pg) if x[0].strip() == old or (pre and x[0].strip().startswith(old))]
    assert m, (pg.number + 1, old)
    t, r, s = m[0]
    wipe(pg, [r])
    if not new: return
    x = {'l': r.x0, 'r': r.x1, 'c': (r.x0 + r.x1) / 2}[align]
    put(pg, (x, s['origin'][1]), new, size or s['size'], '#%06x' % s['color'], ('Bold' in s['font']) if bold is None else bold, align)


def html(pg, rect, h, size=16.5, minscale=0.8):
    spare, sc = pg.insert_htmlbox(pymupdf.Rect(rect), f'<div style="font-size:{size}px">{h}</div>', css=CSS, archive=arch, scale_low=minscale)
    assert spare >= 0, (pg.number + 1, 'tran khung', sc)
    if sc < 1: print('  thu nho trang', pg.number + 1, round(sc, 2))


def box(pg, r, fill, line, w=1.5, rad=.03): pg.draw_rect(pymupdf.Rect(r), color=rgb(line), fill=rgb(fill), width=w, radius=rad)


def msg(pg, h, size=17):
    box(pg, (48, 661, 1391, 747), '#fffdf7', '#d99a26', 1.5, .05)
    pg.draw_rect(pymupdf.Rect(57, 674, 65, 734), color=rgb('#d99a26'), fill=rgb('#d99a26'))
    html(pg, (77, 690, 1380, 742), f'<span style="color:#a16a0c"><b>THÔNG ĐIỆP CHÍNH: {h}</b></span>', size)


P = {i + 1: d[i] for i in range(len(d))}
for q_ in list(d) + [src[23]]: q_.wrap_contents()

# xoa so trang cu truoc
for i in range(len(d)):
    for t, r, s in lines(d[i]):
        if re.fullmatch(r'\s*\d+\s*/\s*2[5-8]\s*', t): wipe(d[i], [r])
for t, r, s in lines(src[23]):
    if t.startswith('Wilcoxon: mức') or t.startswith('Phần IV') or t.strip() == '21/26': wipe(src[23], [r])

# chan trang theo dung phan
for i in (4, 5, 6, 7): swap(P[i], 'Phần II · Dữ liệu & Module 1', 'Phần I · Dữ liệu')
for i in (9, 10, 11): swap(P[i], 'Phần II · Dữ liệu & Module 1', 'Phần II · Cách tiếp cận Residual')
put(P[2], (1245, 462), 'Walk-Forward LSTM', 16.5, '#142133', align='c')

# 1 bia
swap(P[1], 'Môn học: IS403', 'Môn học: IS403 – Phân tích dữ liệu kinh doanh', pre=True)
names = [l for l in open(ROOT + 'docs/project-is403.md', encoding='utf8') if 'Thành viên:' in l][0]
mem = re.findall(r'([^,:]+?) \((\d{8})\)', names.split('Thành viên:')[1]); assert len(mem) == 5
mem = [f'{a.strip()} ({b})' for a, b in mem]
put(P[1], (89, 722), 'Thành viên: ' + '  ·  '.join(mem[:3]), 18, '#0b1f3a', True)
put(P[1], (89, 752), '  ·  '.join(mem[3:]), 18, '#0b1f3a', True)

# 7 Copper
p = P[7]
swap(p, '17/24', 'FS02–FS03: 17/24', 'c'); swap(p, '14/24', 'FS04–FS05: 14/24', 'c'); swap(p, 'Giải thích :', '')
html(p, (45, 526, 1395, 764), '''<p><b>Giải thích</b></p>
<p>▪ MAE là trung bình của LSTM và GRU <b>Direct</b> (không SA, seed 42): 24 cặp = 2 mô hình × 4 tỷ lệ chia × 3 cách huấn luyện.</p>
<p>▪ DM-HAC (Newey–West), Holm trên 48 phép: có Copper thấp hơn có ý nghĩa ở <b>17/24</b> và <b>14/24</b> cặp; mỗi nhóm có 3 cặp ngược lại.</p>
<p>▪ Không đúng với mọi mô hình: SA-LSTM Direct (TB 5 seed, 6 bối cảnh) lại có FS02 0.5121 &gt; FS03 0.4418.</p>
<p>▪ Nhánh <b>Residual</b>: Wilcoxon 60 cặp, Holm p = 0.566 (FS02–FS03) và 0.106 (FS04–FS05), chưa thấy khác biệt có ý nghĩa.</p>
<p><span style="color:#b45309"><b>Kết luận: lịch sử Copper giúp LSTM/GRU Direct; ở nhánh Residual chưa có bằng chứng bỏ Copper làm kết quả kém đi.</b></span></p>''', 18.5)

# 11 bang Residual
p = P[11]
for o, n in (('0.2923 → 0.0779', '0.3517 → 0.0776'), ('0.5458 → 0.0770', '0.6972 → 0.0770'), ('0.3820 → 0.0805', '0.3820 → 0.0806'), ('−13.34 đến −6.26', '−13.34 đến −6.28')):
    if '→' in o:
        m = [x for x in lines(p) if x[0].strip() == o][0]; wipe(p, [m[1]])
        a, z_ = n.split('→'); y_ = m[2]['origin'][1]
        put(p, (m[1].x0, y_), a + '→ ', 15.5, '#000000'); put(p, (m[1].x0 + fr.text_length(a + '→ ', 15.5), y_), z_.strip(), 15.5, '#000000', True)
    else: swap(p, o, n, size=15.5, bold=False)
swap(p, '4/4 FS', '6/6 FS'); swap(p, '4/4 FS', '6/6 FS')
html(p, (36, 596, 580, 762), '''<p>MAE trung bình 6 bộ FS, 90/10 Expanding. GRU, LSTM: seed 42; các dòng còn lại: TB 5 seed.</p>
<p>DM &lt; 0: Residual tốt hơn Direct. Khoảng DM tính qua các FS được kiểm định.</p><p>* iTransformer: nhóm chỉ kiểm định DM ở FS06.</p>
<p>MAE ghi trong biểu đồ trên là TB 5 seed walk-forward (FS06).</p>''', 14)

swap(P[17], 'Kiến trúc iTransformer', 'Kiến trúc iTransformer  ·  Direct vs Residual  ·  Hybrid ARIMA–GRU  ·  Walk-Forward LSTM  ·  Xếp hạng  ·  Kiểm định Wilcoxon', 'c', pre=True)

# 16 chu thich mau de len bang
p = P[16]
pix = p.get_pixmap(dpi=72)
for g_ in p.get_drawings():
    r_ = g_['rect']
    if 688 < r_.y0 and r_.y1 < 716 and r_.width < 40 and r_.x0 > 20: c_ = pix.pixel(int(r_.x0) + 3, int(r_.y0) - 4); p.draw_rect(r_ + (-1, -1, 1, 1), color=None, fill=[v_ / 255 for v_ in c_[:3]]); print('o mau', r_)
for t in ('TPE thấp hơn SA', 'SA thấp hơn TPE', 'Recency: tăng trọng số cho dữ liệu gần đây.'): swap(p, t, '')
put(p, (1386, 292), 'Xanh: TPE thấp hơn · Cam: SA thấp hơn · Recency: tăng trọng số dữ liệu gần đây', 13, '#596b80', align='r')

# 21
p = P[21]
for t in ('▪ 8 phương pháp', '▪ iTransformer Residual thấp', '▪ Chênh lệch nhỏ'): swap(p, t, '', pre=True)
html(p, (66, 462, 634, 636), '''<div style="color:#b52b27"><p>▪ <b>24 cấu hình = 4 FS có Copper (FS01, 02, 04, 06) × 6 bối cảnh; 8 phương pháp, đủ 5 seed.</b></p>
<p>▪ iTransformer thấp hơn Hybrid 0.85% và TPE 0.97%; cần kiểm định ghép cặp.</p>
<p>▪ <b>Naive TB 0.074691, thấp hơn cả 4 nhánh Residual.</b></p>
<p>▪ Đủ 6 FS (36 cấu hình): iTransformer 0.077611, SA 0.080259, TPE 0.080403, Hybrid 0.082329.</p></div>''', 15.5)
swap(p, 'THÔNG ĐIỆP CHÍNH:', '', pre=True)
html(p, (77, 690, 1380, 742), '<span style="color:#a16a0c"><b>THÔNG ĐIỆP CHÍNH: iTransformer Residual dẫn đầu về MAE, hạng TB và số cấu hình thắng, nhưng MAE TB chưa vượt Naive.</b></span>', 17.1)

# 22
p = P[22]
swap(p, 'Wilcoxon: mức độ nhất quán', 'Wilcoxon: mức độ nhất quán trên 24 cấu hình', pre=True)
for t in ('▪ Đơn vị ghép', '▪ Các test split', 'lập.'): swap(p, t, '', pre=True)
html(p, (800, 560, 1385, 644), '''<div style="color:#b52b27"><p>▪ 24 cấu hình của 4 FS có Copper; đơn vị ghép là cấu hình, các test lồng nhau.</p>
<p>▪ Đủ 6 FS (36 cấu hình), iTransformer khác có ý nghĩa với cả SA (Holm p = 0.0153), Hybrid và TPE (0.0038).</p></div>''', 15)
swap(p, 'THÔNG ĐIỆP CHÍNH:', '', pre=True)
html(p, (77, 690, 1380, 742), '<span style="color:#a16a0c"><b>THÔNG ĐIỆP CHÍNH: Trên 24 cấu hình có Copper, iTransformer Residual dẫn đầu nhưng chưa vượt Hybrid và TPE với ý nghĩa thống kê.</b></span>', 17.1)

# 23 Wilcoxon 7x7, so tinh thang tu CSV
p = P[23]
v = pd.read_csv(R + 'benchmark/group_wilcoxon_signed_rank_tests.csv', encoding='utf-8-sig')
v = v[v.family == 'Cross_Method_Pairwise']; w = v[v.scope == 'Pooled 80/20 + 90/10']
assert len(w) == 21 and (w.n_pairs == 60).all()
order = ['PP4: WF Expanding', 'PP3: iTransformer', 'PP4: WF Rolling', 'PP2: SA-LSTM', 'PP2: TPE-LSTM', 'PP5: Hybrid ARIMA-GRU', 'PP5: Hybrid WF-63']
assert set(order) == set(w.label_A) | set(w.label_B)


def mae(sc, l): return [(a.mean_MAE_A if a.label_A == l else a.mean_MAE_B) for a in v[v.scope == sc].itertuples() if l in (a.label_A, a.label_B)][0]


rk = ['1', '2', '3', '4', '5', '6–7', '6–7']; rows = ''
for i, l in enumerate(order):
    r = w[(w.label_A == l) | (w.label_B == l)]
    W, T = int((r.conclusion_holm == f'{l} lower MAE').sum()), int(r.conclusion_holm.str.startswith('Tie').sum())
    m = [mae(s, l) for s in ('80/20 Exp/WF (6 FS x 5 seeds)', '90/10 Exp/WF (6 FS x 5 seeds)', 'Pooled 80/20 + 90/10')]
    print(l, [round(x, 5) for x in m], W, T, len(r) - W - T)
    rows += f'<tr><td>{rk[i]}</td><td class="l"><b>{l}</b></td><td>{m[0]:.5f}</td><td>{m[1]:.5f}</td><td><b>{m[2]:.5f}</b></td><td>{W} / {T} / {len(r) - W - T}</td></tr>'
box(p, (48, 112, 1391, 162), '#f4f7fc', '#163a66', 1.5, .1)
html(p, (70, 124, 1380, 160), '<b>Nhánh Residual · gộp 80/20 và 90/10 · n = 60 cặp mỗi phép (6 FS × 5 seed × 2 mốc) · Holm cho 21 phép · α = 0.05</b>', 16.5)
html(p, (48, 180, 885, 645), '<table><tr><th>Hạng</th><th>Phương pháp</th><th>MAE 80/20</th><th>MAE 90/10</th><th>MAE gộp</th><th>Thắng / Hòa / Thua</th></tr>' + rows.replace('<td>', '<td style="padding:15px 8px">').replace('<td class="l">', '<td class="l" style="padding:15px 8px">') + '</table>', 18.5)
box(p, (905, 180, 1391, 645), '#f3f4fd', '#3b4cca', 1.5, .03)
html(p, (925, 194, 1375, 642), '''<p style="color:#3b4cca"><b>Đọc kết quả</b></p>
<p>▪ <b>WF Expanding</b> không thua mô hình nào; thắng TPE-LSTM (p = 0.0022), WF Rolling (0.0017) và hai nhánh Hybrid (&lt; 0.0001).</p>
<p>▪ <b>iTransformer</b> không thua; thắng hai nhánh Hybrid (p &lt; 0.001); hòa WF Expanding (p = 1.000).</p>
<p>▪ <b>SA-LSTM</b> hòa cả 6 đối thủ; <b>TPE-LSTM</b> chỉ thua WF Expanding.</p>
<p style="color:#b52b27"><b>Giới hạn</b></p>
<p>▪ Xếp hạng theo điểm ròng thắng − thua, không theo MAE.</p>
<p>▪ PP1 không vào bảng vì chưa đủ 5 seed ở 90/10.</p>
<p>▪ Chu kỳ train lại khác nhau: PP4 40 phiên, Hybrid WF-63 63 phiên.</p>''', 16.5)
msg(p, 'WF Expanding hạng 1, iTransformer hạng 2; hai phương pháp hòa nhau, chưa tách được bằng thống kê.')

# 24 -> Walk-Forward LSTM
q = P[24]
swap(q, 'Wilcoxon: mức độ', 'Walk-Forward LSTM: huấn luyện lại theo cửa sổ thời gian', pre=True)
box(q, (25, 127, 1415, 512), '#f1f4fb', '#3b4cca', 1.5, .03)
ir = pymupdf.Rect(170, 146, 1270, 508)
png = R + 'pipelines/07_walkforward_lstm.png'; pm = pymupdf.Pixmap(png); k = min(ir.width / pm.width, ir.height / pm.height)
x0, y0 = (1440 - pm.width * k) / 2, 146 + (362 - pm.height * k) / 2
q.draw_rect(pymupdf.Rect(x0 - 8, 146, x0 + pm.width * k + 8, 508), color=(1, 1, 1), fill=(1, 1, 1))
q.insert_image(pymupdf.Rect(x0, y0, x0 + pm.width * k, y0 + pm.height * k), filename=png)
f = k * pm.width / 2000
# dong "5 seeds: FS02 90/10 Expanding only" trong hinh da cu so voi CSV 5 seed du 6 FS
q.draw_rect(pymupdf.Rect(x0 + 845 * f, y0 + 208 * f, x0 + 1066 * f, y0 + 221 * f), color=(1, 1, 1), fill=(1, 1, 1), width=0)
q.draw_rect(pymupdf.Rect(45, 112, 505, 144), color=rgb('#3b4cca'), fill=rgb('#3b4cca'), radius=.2)
put(q, (275, 134), 'Sơ đồ pipeline Walk-Forward LSTM', 17.2, '#ffffff', True, 'c')
b = pd.read_csv(R + 'benchmark/group_ablation_6_feature_sets_all_members.csv').set_index('method')
e, ro = b.loc['WF Expanding Residual (TB 5 seeds)'], b.loc['WF Rolling Residual (TB 5 seeds)']
fs = [f'FS0{i}_MAE' for i in range(1, 7)]
html(q, (25, 530, 865, 650), '<table><tr><th>Residual, 90/10, TB 5 seed</th>' + ''.join(f'<th>{c[:4]}</th>' for c in fs) + '<th>TB 6 FS</th></tr>' + ''.join(f'<tr><td class="l"><b>{n}</b></td>' + ''.join(f'<td>{r[c]:.5f}</td>' for c in fs) + f'<td><b>{r["Mean_MAE_across_FS"]:.5f}</b></td></tr>' for n, r in (('Expanding', e), ('Rolling (W = 756)', ro))) + '</table>', 15.5)
box(q, (880, 526, 1415, 648), '#eef8f2', '#1e7a46', 1.5, .06)
html(q, (895, 534, 1408, 646), f'<p>▪ LSTM 39→111, lr 5e-5; cứ 40 phiên huấn luyện lại từ đầu.</p><p>▪ W, S và cách cập nhật chọn trên validation.</p><p>▪ Expanding chỉ dao động {e[fs].max() - e[fs].min():.5f} giữa 6 FS; Naive 90/10: 0.07708.</p>', 15.5)
msg(q, 'Huấn luyện lại theo thời gian cho kết quả Residual ổn định giữa các bộ đặc trưng, sát mức Naive.')

# 26 han che
p = P[26]
swap(p, 'Phần VI · Kết luận', 'Phần V · Kết luận')
for t in ('▪ Kiểm định Wilcoxon trên 5', 'kiểm định thấp.', '▪ Tăng thêm lượt', 'kiểm định theo ngày', 'tương quan (DM-HAC'): swap(p, t, '', pre=True)
html(p, (72, 293, 470, 420), '<p style="line-height:1.4"><span style="color:#b52b27">▪</span> <b>Bốn tập test lồng nhau</b>; số seed và chu kỳ huấn luyện lại chưa đều giữa các phương pháp.</p>', 19.2)
html(p, (528, 156, 915, 250), '<p style="line-height:1.4"><span style="color:#a16a0c">▪</span> <b>Thống nhất số seed, cách chia và chu kỳ huấn luyện lại</b> (40 và 63 phiên) giữa các phương pháp.</p>', 19.2)

# 27 tham khao
p = P[27]
for pat, keep in (('International Conference on Learning', 'International Conference on Learning Representations (ICLR 2024).'), ('Proceedings of the 25th', 'Proceedings of the 25th ACM SIGKDD (KDD 2019).')):
    m = [x for x in lines(p) if x[0].startswith(pat)][0]; wipe(p, [m[1]]); put(p, (m[1].x0, m[2]['origin'][1]), keep, m[2]['size'], '#%06x' % m[2]['color'])
five = [x for x in lines(p) if x[0].strip() == '[5]'][0]; zz = [x for x in lines(p) if x[0].startswith('Zhang, G. P.')][0]; nn = [x for x in lines(p) if x[0].startswith('Neurocomputing')][0]; dy = 80
cy = (five[1].y0 + five[1].y1) / 2 + dy
p.draw_rect(pymupdf.Rect(60, cy - 25, 126, cy + 25), color=rgb('#163a66'), fill=rgb('#163a66'), radius=.15); put(p, ((five[1].x0 + five[1].x1) / 2, five[2]['origin'][1] + dy), '[6]', five[2]['size'], '#ffffff', True, 'c')
put(p, (zz[1].x0, zz[2]['origin'][1] + dy), 'Kim, T., Kim, J., Tae, Y., Park, C., Choi, J.-H., & Choo, J. (2022). Reversible Instance Normalization for Accurate Time-Series', zz[2]['size'], '#%06x' % zz[2]['color'])
put(p, (zz[1].x0, zz[2]['origin'][1] + dy + 25), 'Forecasting against Distribution Shift. International Conference on Learning Representations (ICLR 2022).', zz[2]['size'], '#%06x' % zz[2]['color'])

# trang Ket luan (moi) sau trang 25
kl = d.new_page(25, 1440, 810); kl.show_pdf_page(kl.rect, src, 23)
put(kl, (50, 60), 'Kết luận', 32.2, '#ffffff', True); put(kl, (45, 791), 'Phần V · Kết luận', 15.8, '#dce6f2')
C = [('Dữ liệu đầu vào', 'Nhánh Residual, gộp 80/20 và 90/10 (60 cặp): <b>FS01 (chỉ Copper) có MAE thấp hơn có ý nghĩa</b> so với FS02–FS05 (Holm p ≤ 0.0226), hòa FS06 (p = 0.1058). Thêm biến chưa chắc giúp dự báo.'),
     ('Residual', '<b>Residual tốt hơn Direct ở 43/43 phép DM</b> (90/10, p &lt; 0.001). MAE trung bình 60 cặp: 0.08003 so với 0.55676.'),
     ('TPE và SA', 'TPE có MSE thấp hơn SA ở 10/18 bối cảnh; trên toàn lưới Residual (180 cặp) SA nhỉnh hơn nhẹ (p = 0.0133). <b>Chưa thấy TPE luôn tốt hơn SA.</b>'),
     ('Kiến trúc', 'Wilcoxon 7×7: <b>WF Expanding hạng 1</b> (4 thắng, 2 hòa), <b>iTransformer hạng 2</b> (2 thắng, 4 hòa), hai phương pháp hòa nhau; Hybrid ARIMA–GRU hạng 6–7.'),
     ('So với Naive', 'Các mô hình Residual quanh mức Naive: ở 90/10 Naive 0.07708, Residual tốt nhất 0.07695. <b>Chưa đủ để khẳng định vượt Naive.</b>')]
for i, (t, x) in enumerate(C):
    y = 112 + i * 107
    box(kl, (48, y, 1391, y + 97), '#f4f7fc', '#163a66', 1.2, .08); kl.draw_rect(pymupdf.Rect(48, y, 110, y + 97), color=rgb('#163a66'), fill=rgb('#163a66')); put(kl, (79, y + 59), str(i + 1), 28, '#f2c96b', True, 'c')
    put(kl, (128, y + 55), t, 19, '#163a66', True); html(kl, (330, y + (34 if i in (1, 4) else 22), 1378, y + 96), x, 18)
msg(kl, 'Cách đặt mục tiêu (Residual) ảnh hưởng đến sai số lớn hơn việc chọn kiến trúc.')

# dua Walk-Forward ve sau Hybrid (trang 20), danh lai so trang
d.move_page(23, 20)
N = len(d)
for i in range(1, N):
    pg = d[i]; t = pg.get_text()
    sa = 'SA và TPE với LSTM Residual' in t
    foot = 'IS403.R11 · Nhóm 15 – Dự báo' in t
    put(pg, (1386 if sa else 1393 if foot else 1389, 796 if sa else 791 if foot else 785), f'{i + 1}/{N}', 13.5 if sa else 15.8, '#163a66' if i == N - 1 else '#f2c96b', True, 'r')
d.set_metadata({'title': 'IS403.R11 - Nhóm 15 - Dự báo giá đồng', 'author': 'Nhóm 15'})
d.save(S + 'final.pdf', garbage=4, deflate=True); print('xong', N)
for i in range(N): pymupdf.open(S + 'final.pdf')[i].get_pixmap(dpi=96).save(S + f'f{i + 1:02d}.png')
