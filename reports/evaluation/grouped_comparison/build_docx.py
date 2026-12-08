"""Dựng báo cáo Word trả lời góp ý của thầy. Mọi số lấy từ tables/."""
from pathlib import Path

import pandas as pd

from docx_appendix import add_appendices
from docx_helpers import BAD_FILL, GOOD_FILL, Report, pval, vi
from load_predictions import CONTEXTS, FS_LIST, OUT

HERE = Path(__file__).resolve().parent
FIG = HERE / "figures"
TARGET = HERE / "grouped_comparison_report.docx"
OBJ = {"residual": "Residual", "direct": "Direct"}
CTX = ["80/20 Exp.", "90/10 Exp.", "90/10 Roll.", "90/10 Rec.", "92,5/7,5 Exp.", "95/5 Exp."]
OLD_SLIDE_P = {"SA-LSTM": "0,0451", "Hybrid ARIMA-GRU": "0,1575", "TPE-LSTM": "0,1688"}  # slide 23, bản PDF nộp


def read(name: str) -> pd.DataFrame:
    return pd.read_csv(OUT / f"{name}.csv")


def verdict_counts(df: pd.DataFrame, obj: str) -> tuple[int, int, int]:
    v = df[df["objective"] == obj]["verdict"]
    return int((v == "TPE tốt hơn").sum()), int((v == "SA tốt hơn").sum()), int((v == "Chưa rõ").sum())


def summary(r: Report) -> None:
    w, day, s = read("g2_sa_vs_tpe_wilcoxon_by_fs"), read("g2_sa_vs_tpe_daily_dm_80_20"), read("g2_search_quality").set_index("objective")
    cells = read("g2_sa_vs_tpe_cells")
    wins = cells.groupby("objective")["MAE_tpe_better"].sum()
    rt, rs, ru = verdict_counts(w, "residual")
    dt, ds, du = verdict_counts(w, "direct")
    r.doc.add_heading("So sánh kết quả tách theo từng đề xuất", 0)
    r.para("Nhóm 15, IS403.R11, dự báo giá đồng. Lập ngày 01/12/2026 để trả lời góp ý của thầy. Số liệu theo repo nhóm ở commit "
           "430d395 (01/12/2026), gồm kết quả iTransformer mới của Vĩ.")
    r.heading("Đọc nhanh")
    r.para("Thầy góp ý bảng cũ gom mọi thứ rồi lấy cái tốt nhất nên không thấy từng đề xuất có tốt thật không. Báo cáo này tách thành "
           "sáu so sánh. Mỗi so sánh chỉ đổi một yếu tố và giữ nguyên phần còn lại.")
    r.table("Trả lời ngắn cho ba việc thầy chốt", ["Thầy hỏi", "Trả lời", "Xem"], [
        ["1. TPE có thật sự tốt hơn SA không?",
         f"**Không trên tổng thể.** Residual: TPE thấp hơn SA ở {wins['residual']}/36 ô, chỉ thắng có ý nghĩa ở FS02; SA thắng {rs} bộ, {ru} bộ chưa rõ. "
         f"Direct: {wins['direct']}/36 ô, nhưng {du} bộ chưa rõ và SA thắng {ds} bộ (FS03). TPE tìm được validation thấp hơn ở "
         f"{s.loc['direct', 'tpe_val_wins']}/30 lượt Direct, nhưng lợi thế đó không giữ được trên test.", "Mục 3"],
        ["2. Vì sao hiệu chỉnh p bằng Holm?",
         "Vì làm 7 phép cùng lúc. Nếu độc lập, khả năng báo nhầm ít nhất một lần khoảng 30%. Holm giữ khả năng này không quá 5%.", "Mục 7"],
        ["3. Ghép 24 cấu hình thay vì theo ngày thì hạn chế gì?",
         "24 cặp không độc lập (tập test lồng nhau, ba cách train chung một tập test) và mất thông tin theo ngày. Kết luận đổi theo cách ghép: "
         "iTransformer so với TPE có p = " + pval(read("g6_pairing_ways").set_index(["rival", "way"]).loc[("TPE-LSTM", "24 cấu hình"), "p"])
         + " khi ghép 24 cấu hình, nhưng nhỏ hơn 0,0001 khi ghép theo ngày.", "Mục 8"],
    ], [4, 11.2, 1.8], left_cols=3, size=9.5)
    dtp, dsp, dup = verdict_counts(day, "residual")
    r.box("Câu nên đính chính với thầy.",
          "Trong buổi trình bày nhóm nói TPE \"thật sự có cải thiện\" và thắng \"4/6 hay 5/6\" bộ. Ở Residual, TPE chỉ thắng có ý nghĩa 1/6 bộ "
          f"(FS02), cả khi ghép theo lượt chạy lẫn theo ngày (theo ngày: TPE {dtp}, SA {dsp}). Cách nói đúng: hiệu quả của TPE phụ thuộc bộ đặc trưng và mục tiêu học.")


def design(r: Report) -> None:
    r.heading("1. Cách tách bảng và giao thức chung", new_page=True)
    r.table("Sáu so sánh, mỗi so sánh đổi một yếu tố", ["Mục", "Câu hỏi", "Chỉ đổi", "Giữ nguyên"], [
        ["2", "Residual có tốt hơn Direct không?", "Mục tiêu học", "Mô hình, bộ đặc trưng, bối cảnh, seed"],
        ["3", "TPE có tốt hơn SA không?", "Cách dò siêu tham số", "LSTM, mục tiêu, bộ đặc trưng, bối cảnh, seed, 16 lượt thử"],
        ["4", "Mô hình nào tốt hơn, có vượt Naive không?", "Mô hình", "Residual, bộ đặc trưng, tỷ lệ chia"],
        ["5", "Vì sao chọn các bộ đặc trưng, có cần Nhôm, Thiếc?", "Bộ đặc trưng", "Mô hình, mục tiêu, bối cảnh, seed"],
        ["6", "Cách train và tỷ lệ chia có ảnh hưởng không?", "Cách train hoặc tỷ lệ", "Mô hình, Residual, trung bình 6 bộ"],
        ["7 và 8", "Holm và cách ghép cặp có làm đổi kết luận không?", "Cách kiểm định", "Dữ liệu kết quả"],
    ], [1.2, 5.6, 3.6, 6.6], left_cols=4, size=9)
    win = read("g6_test_windows")
    rows = [[{0.8: "80/20", 0.9: "90/10", 0.925: "92,5/7,5", 0.95: "95/5"}[x["ratio"]],
             {"expanding": "Expanding", "rolling_756": "Rolling 756", "recency_weighted": "Recency"}[x["scheme"]],
             pd.Timestamp(x["start"]).strftime("%d/%m/%Y"), pd.Timestamp(x["end"]).strftime("%d/%m/%Y"), str(x["n_days"])]
            for _, x in win.iterrows()]
    r.table("Sáu bối cảnh đánh giá (trả lời: nhiều tỷ lệ chia hay nhiều tập test)", ["Tỷ lệ", "Cách train", "Test từ", "Test đến", "Số phiên"],
            rows, [3, 4, 4, 4, 2], left_cols=2, size=9)
    r.para("Mọi mô hình chia theo cùng mốc thời gian, test đều kết thúc 13/11/2026. Sáu bộ đặc trưng nhân sáu bối cảnh thành 36 ô. "
           "SA-LSTM, TPE-LSTM, iTransformer, Hybrid chạy 5 seed (41–45). LSTM, GRU, Ridge của PP1 chỉ có seed 42, nên khi đọc cần lưu ý. Không gồm Hybrid walk-forward 63 phiên (chu kỳ train khác) và các lần chạy SA-LSTM Direct riêng của PP1 (V21–V25), vì không ghép cặp được với sáu bối cảnh này.")
    r.table("Sáu chỉ số dùng trong báo cáo", ["Chỉ số", "Ý nghĩa", "Tốt hơn khi"], [
        ["MAE", "Sai lệch trung bình, USD/lb. Chỉ số chính", "Thấp"], ["RMSE", "Như MAE nhưng phạt nặng ngày sai lớn", "Thấp"],
        ["MSE", "Bình phương của RMSE trong từng lượt chạy", "Thấp"], ["MAPE", "Sai lệch theo phần trăm giá", "Thấp"],
        ["R²", "Phần biến động giá được giải thích, có thể âm", "Cao"],
        ["DA", "Tỷ lệ đoán đúng chiều tăng giảm (%). Naive không đoán chiều nên để trống", "Cao"],
    ], [2, 11.5, 3.5], left_cols=3, size=9)
    r.para("Các chỉ số được tính lại từ dự báo từng ngày của cả nhóm bằng một công thức chung, rồi đối chiếu với CSV của từng bạn: MAE, RMSE, MAPE, R², DA (chỉ số nào CSV có) khớp trên 2.280 lượt chạy "
           "(PP4 tính DA bỏ 2 phiên giá không đổi, ở đây dùng chung cách của bốn bạn còn lại). MASE không lập bảng riêng vì trong cùng bối cảnh nó chỉ là MAE chia một hằng số.")


def part_residual(r: Report) -> None:
    d = read("g1_residual_vs_direct_summary")
    r.heading("2. Residual so với Direct", new_page=True)
    holdout = d[~d["label"].str.startswith("WF")]
    total, wins = int(holdout["n_pairs"].sum()), int(holdout["MAE_res_wins"].sum())
    r.para(f"**Kết luận:** Residual có MAE thấp hơn ở {wins}/{total} cặp holdout, với mọi mô hình. Đây là kết quả chắc chắn nhất của nhóm.")
    r.figure(FIG / "fig1_direct_vs_residual.png", "MAE của Direct và Residual theo từng mô hình (trung bình các cặp)", 14.5)
    for c, name, digits in (("MAE", "MAE (USD/lb)", 5), ("RMSE", "RMSE (USD/lb)", 5), ("MSE", "MSE", 5), ("MAPE", "MAPE (%)", 3),
                            ("R2", "R²", 4), ("DA", "DA (%)", 2)):
        rows = []
        for _, x in d.iterrows():
            row = [x["label"], vi(x[f"{c}_direct"], digits), vi(x[f"{c}_residual"], digits), f"{int(x[f'{c}_res_wins'])}/{int(x['n_pairs'])}"]
            rows.append([*row, pval(x["p_holm_MAE"])] if c == "MAE" else row)
        header = ["Mô hình", "Direct", "Residual", "Residual tốt hơn"] + (["p Holm (8 phép)"] if c == "MAE" else [])
        r.table(f"{name}: Direct so với Residual", header, rows, [4.5, 3, 3, 3.2] + ([3.3] if c == "MAE" else []), size=9)
    r.bullets(["LSTM, GRU: 1 seed, 36 cặp. SA, TPE, iTransformer, Hybrid: 5 seed, 180 cặp. Hybrid so với GRU Direct của cùng người làm (PP5).",
               "WF Expanding, WF Rolling: chỉ có Direct ở 90/10, seed 42, nên 6 cặp. Với 6 cặp, p nhỏ nhất của Wilcoxon là 0,03125, sau Holm không thể xuống dưới 0,05 dù thắng 6/6.",
               "Các cặp dùng chung seed và tập test lồng nhau (mục 8), nên p nhỏ hơn thực tế. Kết luận dựa chủ yếu vào việc Residual thắng mọi cặp.",
               "**DA gần 50% ở cả hai nhánh:** Residual giảm sai số mức giá nhưng chưa cho khả năng đoán chiều. Riêng iTransformer Residual cao hơn Direct ở 153/180 cặp, cũng chỉ lên khoảng 50,7%."])


def part_tpe(r: Report) -> None:
    cells, w, day = read("g2_sa_vs_tpe_cells"), read("g2_sa_vs_tpe_wilcoxon_by_fs"), read("g2_sa_vs_tpe_daily_dm_80_20")
    counts, overall, s = read("g2_sa_vs_tpe_win_counts"), read("g2_sa_vs_tpe_overall"), read("g2_search_quality").set_index("objective")
    r.heading("3. TPE so với SA", new_page=True)
    r.para("**Kết luận:** thay SA bằng TPE không giảm sai số một cách ổn định. Ở Residual, TPE chỉ tốt hơn rõ ở FS02 và kém hơn ở FS01, FS03, FS05. "
           "Ở Direct, kiểm định theo lượt chạy phần lớn chưa đủ bằng chứng; theo ngày thì TPE tốt hơn ở FS02, FS04 còn SA tốt hơn ở FS01, FS03, FS06, tức không có chiều chung.")
    r.heading("3.1. Từng ô: bộ đặc trưng × bối cảnh", 2)
    r.figure(FIG / "fig2_sa_vs_tpe_heatmap.png", "MAE của TPE so với SA (%), trung bình 5 seed. Số âm, màu xanh: TPE tốt hơn", 15)
    for obj in ("residual", "direct"):
        p = cells[cells["objective"] == obj].set_index(["fs", "ratio", "scheme"])
        rows = []
        for fs in FS_LIST:
            for name, col in (("SA", "MAE_a"), ("TPE", "MAE_b")):
                rows.append([fs, name, *[vi(p.loc[(fs, *c), col], 5) for c in CONTEXTS]])

        def best(i: int, j: int, p: pd.DataFrame = p) -> bool:
            if j < 2:
                return False
            better = bool(p.loc[(FS_LIST[i // 2], *CONTEXTS[j - 2]), "MAE_tpe_better"])
            return better == (i % 2 == 1)

        r.table(f"MAE {OBJ[obj]}: SA và TPE (ô tốt hơn tô xanh, in đậm)", ["Bộ", "Cách dò", *CTX], rows,
                [1.4, 1.6, 2.3, 2.3, 2.3, 2.3, 2.5, 2.3], fill=lambda i, j, b=best: GOOD_FILL if b(i, j) else None, bold=best, left_cols=2)
    r.para("RMSE, MSE, MAPE, R², DA có bảng riêng ở Phụ lục B.")
    r.heading("3.2. Từng chỉ số: TPE thắng mấy bối cảnh trong 6", 2)
    names = {"MAE": "MAE", "RMSE": "RMSE", "MSE": "MSE", "MAPE": "MAPE", "R2": "R²", "DA": "DA"}
    for obj in ("residual", "direct"):
        c = counts[counts["objective"] == obj].pivot(index="metric", columns="fs", values="ctx_wins").loc[list(names)]
        rows = [[names[m], *[f"{int(v)}/6" for v in c.loc[m, FS_LIST]], f"{int(c.loc[m].sum())}/36"] for m in names]
        r.table(f"{OBJ[obj]}: số bối cảnh TPE tốt hơn SA", ["Chỉ số", *FS_LIST, "Tổng"], rows, [2.4, 2, 2, 2, 2, 2, 2, 2.4],
                fill=lambda i, j, c=c: None if not 1 <= j <= 6 else (GOOD_FILL if c.iloc[i, j - 1] > 3 else BAD_FILL if c.iloc[i, j - 1] < 3 else None), size=9)
    mse = counts[(counts["objective"] == "residual") & (counts["metric"] == "MSE")].set_index("fs")["ctx_wins"]
    r.para(f"Dòng MSE Residual khớp slide 16: FS02 {mse['FS02']}/6, FS04 {mse['FS04']}/6, FS06 {mse['FS06']}/6. Slide chỉ trình bày ba bộ này. "
           f"Ba bộ còn lại là FS01 {mse['FS01']}/6, FS03 {mse['FS03']}/6, FS05 {mse['FS05']}/6.")
    r.heading("3.3. Kiểm định theo từng bộ đặc trưng", 2)
    r.figure(FIG / "fig3_sa_vs_tpe_runs.png", "Mỗi chấm là một lượt chạy (bối cảnh × seed). Vạch đen là trung vị, số phía trên là số lượt TPE tốt hơn", 15)
    for obj in ("residual", "direct"):
        g = w[w["objective"] == obj]
        rows = [[x["fs"], vi(x["MAE_SA"]), vi(x["MAE_TPE"]), vi(x["median_diff"], 5, True), f"{x['run_wins']}/{x['n']}", pval(x["p"]), pval(x["p_holm"]), x["verdict"]]
                for _, x in g.iterrows()]
        verdicts = g["verdict"].tolist()
        r.table(f"{OBJ[obj]}: Wilcoxon theo lượt chạy, n = 30 mỗi bộ, Holm cho 6 bộ",
                ["Bộ", "MAE TB SA", "MAE TB TPE", "Trung vị TPE − SA", "TPE thắng", "p thô", "p Holm", "Kết luận"], rows,
                [1.3, 2.1, 2.1, 2.5, 1.9, 2, 2, 2.6],
                fill=lambda i, j, v=verdicts: (GOOD_FILL if v[i].startswith("TPE") else BAD_FILL if v[i].startswith("SA") else None) if j == 7 else None)
    for obj in ("residual", "direct"):
        g = day[day["objective"] == obj]
        rows = [[x["fs"], vi(x["mean_diff"], 5, True), f"{x['days_tpe_better']}/{x['n_days']}", vi(x["dm"], 2), pval(x["p_holm"]), x["verdict"]] for _, x in g.iterrows()]
        verdicts = g["verdict"].tolist()
        r.table(f"{OBJ[obj]}: DM-HAC theo ngày, 80/20 Expanding (542 phiên), Holm cho 6 bộ",
                ["Bộ", "TB TPE − SA (MAE)", "Số ngày TPE tốt hơn", "DM", "p Holm", "Kết luận"], rows, [1.6, 3.4, 3.4, 2.2, 2.6, 3.2],
                fill=lambda i, j, v=verdicts: (GOOD_FILL if v[i].startswith("TPE") else BAD_FILL if v[i].startswith("SA") else None) if j == 5 else None, size=9)
    r.para("DM theo ngày dùng sai số tuyệt đối mỗi ngày, trung bình 5 seed. Phép này coi các mạng đã train là cố định nên p rất nhỏ; nó không tính dao động giữa các lần train. "
           "Vì vậy cần đọc cùng bảng Wilcoxon theo lượt chạy. Ngược lại, 30 lượt chạy mỗi bộ không hoàn toàn độc lập vì sáu tập test lồng nhau (mục 8), nên p của Wilcoxon cũng nhỏ hơn thực tế.")
    o = overall.set_index(["objective", "metric"])
    rows = [[OBJ[obj], names[m], vi(o.loc[(obj, m), "mean_SA"], 4), vi(o.loc[(obj, m), "mean_TPE"], 4), vi(o.loc[(obj, m), "median_SA"], 4), vi(o.loc[(obj, m), "median_TPE"], 4),
             f"{int(o.loc[(obj, m), 'tpe_run_wins'])}/180", pval(o.loc[(obj, m), "p"])] for obj in ("residual", "direct") for m in names]
    r.table("Gộp 180 lượt, chỉ để tham khảo (gộp che mất khác biệt giữa các bộ)", ["Mục tiêu", "Chỉ số", "TB SA", "TB TPE", "Trung vị SA", "Trung vị TPE", "TPE thắng", "p thô"],
            rows, [2.1, 1.8, 2.1, 2.1, 2.3, 2.4, 2.1, 2.1], left_cols=2)
    r.para("Với Direct, trung bình MAE của TPE thấp hơn nhưng trung vị lại cao hơn: TPE bớt được một số lượt SA sai rất lớn, còn lượt chạy điển hình thì không tốt hơn.")
    r.heading("3.4. Vì sao TPE không thắng trên test?", 2)
    a, b = s.loc["direct"], s.loc["residual"]
    rows = [[OBJ[k], f"{int(x['tpe_val_wins'])}/30", vi(x["median_val_change_pct"], 1, True) + "%", pval(x["p_val"]), f"{int(x['tpe_test_wins'])}/30",
             vi(x["median_test_change_pct"], 1, True) + "%", pval(x["p_test"]), vi(x["spearman_val_test"], 2)] for k, x in (("direct", a), ("residual", b))]
    r.table("Chất lượng dò tham số (16 lượt thử, 80/20) so với kết quả test 80/20", ["Mục tiêu", "TPE thắng validation", "Trung vị val", "p val", "TPE thắng test", "Trung vị test", "p test", "Tương quan val–test"],
            rows, [2, 2.3, 2, 2, 2.1, 2.1, 1.9, 2.6])
    r.figure(FIG / "fig4_search_validation_vs_test.png", "Mỗi chấm là một cặp bộ đặc trưng × seed. Góc dưới trái: TPE tốt hơn ở cả validation và test", 14.5)
    r.bullets([
        f"**Direct:** TPE dò tốt hơn SA rõ rệt, validation thấp hơn ở {int(a['tpe_val_wins'])}/30 cặp (trung vị {vi(a['median_val_change_pct'], 1, True)}%). "
        f"Nhưng test chỉ tốt hơn ở {int(a['tpe_test_wins'])}/30 cặp. Điểm tốt trên validation không chuyển thành điểm tốt trên test.",
        f"**Residual:** hai cách dò ngang nhau ngay trên validation ({int(b['tpe_val_wins'])}/30, p = {pval(b['p_val'])}), có thể vì sai số đã sát Naive nên siêu tham số ít ảnh hưởng (nhóm chưa kiểm chứng nguyên nhân này).",
        f"**Tương quan giữa mức cải thiện validation và test** là {vi(a['spearman_val_test'], 2)} (Direct) và {vi(b['spearman_val_test'], 2)} (Residual): không dương. Điều này phù hợp với việc khớp quá mức validation, nhưng mỗi nhánh chỉ có 30 cặp.",
        f"**Thời gian dò** gần như bằng nhau: Direct SA {vi(a['wall_SA'], 0)} giây, TPE {vi(a['wall_TPE'], 0)} giây mỗi lần; Residual {vi(b['wall_SA'], 0)} và {vi(b['wall_TPE'], 0)} giây.",
        f"**FS02 Residual:** MAE của SA dao động mạnh (độ lệch chuẩn {vi(w.set_index(['objective', 'fs']).loc[('residual', 'FS02'), 'std_SA'], 4)} so với "
        f"{vi(w.set_index(['objective', 'fs']).loc[('residual', 'FS02'), 'std_TPE'], 4)} của TPE). TPE ổn định hơn ở bộ này.",
    ])
    r.box("Gợi ý trả lời thầy.", "Dạ, nhóm so TPE với SA trên cùng LSTM, cùng 16 lượt thử, cùng seed. Ở Residual, TPE chỉ tốt hơn có ý nghĩa tại FS02, kém hơn tại FS01, FS03, FS05. "
          "Ở Direct, kết quả không có chiều chung: TPE tối ưu validation tốt hơn nhưng lợi thế đó không giữ được trên test. Vì vậy nhóm không kết luận TPE luôn tốt hơn SA; hiệu quả phụ thuộc bộ đặc trưng. "
          "Nhóm xin rút lại câu \"thắng 4/6 hay 5/6\" ạ.")


def part_methods(r: Report) -> None:
    d = read("g3_methods_residual_36cfg")
    r.heading("4. So sánh mô hình ở nhánh Residual", new_page=True)
    r.para("**Kết luận:** không mô hình nào vượt Naive một cách ổn định. LSTM và GRU Residual sát Naive nhất nhưng mới có 1 seed.")
    r.figure(FIG / "fig5_methods_vs_naive.png", "MAE so với Naive theo từng tỷ lệ chia (Expanding, trung bình 6 bộ đặc trưng)", 16)
    rows = [[x["method"], "" if pd.isna(x["seeds"]) else str(int(x["seeds"])), vi(x["MAE"]), vi(x["RMSE"]), vi(x["MSE"]), vi(x["MAPE"], 3), vi(x["R2"], 4),
             "" if pd.isna(x["beats_naive"]) else f"{int(x['beats_naive'])}/36"] for _, x in d.iterrows()]
    r.table("Trung bình 36 ô, xếp theo MAE (chỉ so khi đủ 36 ô; DA xem Phụ lục C)", ["Mô hình", "Seed", "MAE", "RMSE", "MSE", "MAPE (%)", "R²", "Số ô thắng Naive"], rows,
            [3.8, 1.3, 2, 2, 2, 2, 1.8, 2.8], size=9)
    r.bullets(["WF Expanding, WF Rolling không có trong bảng 36 ô vì chỉ chạy 80/20 và 90/10. Số của hai cách này ở Hình trên và Phụ lục C.",
               "Bảng trung bình chỉ để nhìn tổng thể. Bảng từng chỉ số, từng tỷ lệ chia, từng bộ đặc trưng ở Phụ lục C."])


def part_features(r: Report) -> None:
    pairs, g = read("g4_feature_set_pairs"), read("g4_granger_train_only")
    r.heading("5. Bộ đặc trưng: vì sao có Nhôm và Thiếc?", new_page=True)
    r.para("**Kết luận:** Nhôm và Thiếc được đưa vào vì đồng biến mạnh với đồng, nhưng chưa có bằng chứng chúng giúp dự báo. Ở nhánh Residual, thêm biến thường không giảm sai số.")
    r.figure(FIG / "fig6_feature_sets.png", "MAE Residual so với Naive (%), trung bình 6 bối cảnh. Càng đỏ càng kém Naive", 13)
    for obj in ("residual", "direct"):
        p = pairs[pairs["objective"] == obj].reset_index(drop=True)
        rows = [[f"{x['from']} → {x['to']}", x["method"], vi(x["MAE_from"]), vi(x["MAE_to"]), f"{int(x['improved'])}/{int(x['n'])}", pval(x["p"]), pval(x["p_holm"])] for _, x in p.iterrows()]
        sig = [(x["p_holm"] < 0.05, x["median_diff"] < 0) for _, x in p.iterrows()]
        n_sig = sum(a for a, _ in sig)
        r.table(f"{OBJ[obj]}: đổi bộ đặc trưng, Holm cho {len(p)} phép ({n_sig} phép có ý nghĩa, tô màu)", ["Đổi bộ", "Mô hình", "MAE trước", "MAE sau", "Giảm MAE", "p thô", "p Holm"], rows,
                [2.8, 3.8, 2.2, 2.2, 2, 2.2, 2.2], left_cols=2, fill=lambda i, j, s=sig: (GOOD_FILL if s[i][1] else BAD_FILL) if s[i][0] and j == 6 else None)
    r.bullets(["FS03 → FS02: thêm Copper vào WTI, Gold, Silver. FS05 → FS04: thêm Copper vào Al, Tin, Silver, Gold.",
               "FS01 → FS06: thêm Al, Tin, WTI vào Copper. FS02 → FS04: thay WTI bằng Al, Tin.",
               "**Khoảng trống của thiết kế:** không có cặp bộ nào chỉ khác nhau ở Nhôm và Thiếc, vì WTI luôn đổi cùng. Muốn trả lời dứt điểm cần chạy thêm bộ Copper + Al + Tin."])
    names = ["Aluminium", "Tin", "WTI", "Gold", "Silver"]
    fdr = g.pivot(index="feature", columns="lag", values="p_fdr_bh").loc[names]
    raw = g.pivot(index="feature", columns="lag", values="p").loc[names]
    rows = [[n, *[f"{pval(raw.loc[n, k])} / {pval(fdr.loc[n, k])}" for k in fdr.columns]] for n in names]
    r.table("Granger trên lợi suất, chỉ dùng train chung đến 06/12/2023. Mỗi ô: p thô / p sau BH-FDR cho 20 phép (tô xanh: p FDR dưới 0,05)",
            ["Biến", *[f"Trễ {k} phiên" for k in fdr.columns]], rows, [3, 3.5, 3.5, 3.5, 3.5],
            fill=lambda i, j, f=fdr: GOOD_FILL if j > 0 and f.iloc[i, j - 1] < 0.05 else None, size=9)
    al_tin = g[g["feature"].isin(["Aluminium", "Tin"])]["p_fdr_bh"]
    r.bullets([f"Nhôm và Thiếc: p FDR nhỏ nhất là {pval(al_tin.min())}, không có ý nghĩa ở độ trễ nào sau hiệu chỉnh (Nhôm trễ 1 phiên có p thô 0,0488, sát ngưỡng). Nhận xét của thầy vẫn đúng. Vàng có ý nghĩa ở trễ 1, 2; Bạc ở trễ 1, 2, 10.",
               "Bảng này là phép tính mới trên đặc tả của notebook V26.1 (độ trễ 1, 2, 5, 10). Các p Granger trên slide 5 cũ chưa tìm được file nguồn và không tái lập được, nên không dùng lại.",
               "Chỉ FS04, FS05, FS06 có Nhôm và Thiếc (FS03 không có). Lý do chọn ban đầu là Spearman theo mức giá giữa đồng và Nhôm 0,917, Thiếc 0,843 (`reports/eda/03_spearman_levels_train.csv`)."])


def part_strategy(r: Report) -> None:
    s, e = read("g5_train_strategy_90_10"), read("g5_split_ratio_expanding")
    r.heading("6. Cách train và tỷ lệ chia", new_page=True)
    order = ["Naive", "LSTM", "GRU", "Ridge", "SA-LSTM", "TPE-LSTM", "iTransformer", "Hybrid ARIMA-GRU"]
    for c, name, digits in (("MAE", "MAE", 5), ("RMSE", "RMSE", 5), ("MAPE", "MAPE (%)", 3), ("DA", "DA (%)", 2)):
        p = s.pivot(index="method", columns="scheme", values=c).loc[order]
        cols = ["expanding", "rolling_756", "recency_weighted"]
        r.table(f"{name} Residual ở 90/10 theo cách train (trung bình 6 bộ)", ["Mô hình", "Expanding", "Rolling 756", "Recency"], [[m, *[vi(v, digits) for v in p.loc[m, cols]]] for m in order], [5, 4, 4, 4], size=9,
                bold=lambda i, j, p=p, cc=c: j > 0 and i > 0 and (p.loc[order[i], cols].iloc[j - 1] == (p.loc[order[i], cols].max() if cc == "DA" else p.loc[order[i], cols].min())))
    best = s[(s["method"] != "Naive")].pivot(index="method", columns="scheme", values="MAE").idxmin(axis=1)
    r.para(f"Expanding có MAE thấp nhất ở {int((best == 'expanding').sum())}/{len(best)} mô hình (in đậm là cách train tốt nhất của mô hình đó).")
    for c, name, digits in (("MAE", "MAE", 5), ("RMSE", "RMSE", 5), ("MAPE", "MAPE (%)", 3), ("DA", "DA (%)", 2)):
        p = e.pivot(index="method", columns="ratio", values=c).loc[order]
        r.table(f"{name} Residual theo tỷ lệ chia (Expanding, trung bình 6 bộ)", ["Mô hình", "80/20", "90/10", "92,5/7,5", "95/5"], [[m, *[vi(v, digits) for v in p.loc[m]]] for m in order], [4.6, 3.1, 3.1, 3.1, 3.1], size=9)
    r.para("Không so MAE giữa các tỷ lệ chia với nhau, vì mỗi tỷ lệ có khoảng test khác nhau; Naive cũng đổi theo. Chỉ so các mô hình trong cùng một cột.")


def part_holm(r: Report) -> None:
    d = read("g6_holm_seven_tests")
    r.heading("7. Vì sao phải hiệu chỉnh p bằng Holm?", new_page=True)
    r.bullets(["Mỗi phép kiểm định ở mức 5% có 5% khả năng báo nhầm khi thật ra không có khác biệt.",
               "Làm 7 phép, nếu độc lập, khả năng nhầm ít nhất một lần là 1 trừ 0,95 mũ 7, khoảng 30%.",
               "Holm xếp p từ nhỏ đến lớn. Phép nhỏ nhất so với 0,05/7, tiếp theo 0,05/6, cho đến 0,05/1; dừng ở phép đầu tiên không đạt. Cách này giữ khả năng nhầm không quá 5% và ít khắt khe hơn Bonferroni (luôn chia 7)."])
    r.figure(FIG / "fig7_holm.png", "iTransformer Residual so với 7 đối thủ, n = 24. Chấm phải nằm bên trái đường bậc thang mới có ý nghĩa", 12)
    for n in (24, 36):
        g = d[d["n_configs"] == n]
        rows = [[f"{x['rival']} {OBJ[x['objective']]}", vi(x["MAE_rival"]), f"{int(x['wins'])}–{int(x['n'] - x['wins'])}", pval(x["p"]), vi(x["holm_threshold"], 4), pval(x["p_holm"]), "Có" if x["p_holm"] < 0.05 else "Chưa"] for _, x in g.iterrows()]
        r.table(f"iTransformer Residual (MAE {vi(g['MAE_iT'].iloc[0])}) so với 7 đối thủ, n = {n}", ["Đối thủ", "MAE đối thủ", "Thắng–thua", "p thô", "Ngưỡng Holm", "p Holm", "Có ý nghĩa"], rows, [4.6, 2.4, 2.2, 2.2, 2.2, 2.2, 2],
                fill=lambda i, j, g=g.reset_index(drop=True): GOOD_FILL if j == 6 and g.loc[i, "p_holm"] < 0.05 else None, size=9)
    x = d[(d["n_configs"] == 24) & (d["objective"] == "residual")].set_index("rival")
    r.table("Slide 23 cũ và số mới sau khi Vĩ cập nhật iTransformer (n = 24)", ["Đối thủ Residual", "p Holm trên slide", "p Holm mới", "Kết luận có đổi?"],
            [[k, v, pval(x.loc[k, "p_holm"]), "Không"] for k, v in OLD_SLIDE_P.items()], [5, 4, 4, 4], size=9)
    sa = x.loc["SA-LSTM", "p_holm"]
    r.para(f"Ba kết luận không đổi, nhưng iTransformer so với SA chỉ vừa đủ ngưỡng (p Holm = {pval(sa)}). Không nên nói \"thắng rõ ràng\". "
           "Dùng đủ 36 cấu hình thì cả ba đối thủ Residual đều khác biệt có ý nghĩa, tức kết luận phụ thuộc việc chọn 24 hay 36 cấu hình.")


def part_pairing(r: Report) -> None:
    d, win = read("g6_pairing_ways"), read("g6_test_windows")
    r.heading("8. Ghép 24 cấu hình thay vì theo ngày: hạn chế gì?", new_page=True)
    r.figure(FIG / "fig8_test_windows.png", "Sáu tập test lồng nhau, cùng kết thúc 13/11/2026", 15)
    total = int(win["n_days"].sum())
    unique = int(win["n_days"].max())
    r.bullets([f"**Hạn chế lớn nhất là các cặp không độc lập.** Cộng sáu tập test được {total} phiên, nhưng chỉ có {unique} phiên khác nhau. Đợt 136 phiên cuối có mặt trong cả sáu bối cảnh. Wilcoxon giả định các cặp độc lập, nên p có thể nhỏ hơn thực tế.",
               "**Mất thông tin theo ngày.** Mỗi cấu hình chỉ còn một MAE, không biết mô hình thắng đều hay thắng nhờ vài ngày.",
               "**Mẫu nhỏ và phụ thuộc cách chọn.** n = 24 chỉ gồm 4 bộ có Copper; thêm FS03, FS05 thành 36 thì kết luận đổi.",
               "**Mỗi cấu hình nặng như nhau,** dù tập test dài 542 hay 136 phiên."])
    ways = list(d["way"].unique())
    for rival, g in d.groupby("rival", sort=False):
        g = g.set_index("way").loc[ways]
        r.table(f"iTransformer Residual so với {rival} Residual: p đổi theo cách ghép", ["Cách ghép", "n", "TB chênh MAE", "p thô", "Dưới 0,05"],
                [[k, str(int(x["n"])), vi(x["mean_diff"], 5, True), pval(x["p"]), "Có" if x["p"] < 0.05 else "Chưa"] for k, x in g.iterrows()], [6, 2, 3.4, 3.2, 2.4],
                fill=lambda i, j, g=g: GOOD_FILL if j == 4 and g["p"].iloc[i] < 0.05 else None, size=9)
    r.figure(FIG / "fig9_pairing_ways.png", "Cùng một so sánh, sáu cách ghép cặp cho p rất khác nhau", 16)
    r.bullets(["**Ghép theo ngày** có 542 cặp và thấy được từng ngày, nhưng sai số các ngày liền nhau có thể tương quan nên dùng DM-HAC. Phép này coi mạng đã train là cố định và chỉ xét một giai đoạn test, nên p rất nhỏ cũng chưa đủ để khái quát.",
               "**Ghép theo 6 bộ đặc trưng** thận trọng nhất: các bộ dùng chung dữ liệu test nhưng không đếm lặp bối cảnh. Khi đó không đối thủ nào có p dưới 0,05.",
               "**Nên báo cáo:** nêu rõ đơn vị ghép, kèm cả hai kết quả (theo cấu hình và theo ngày), và chỉ kết luận khi hai cách cùng chiều."])
    r.box("Gợi ý trả lời thầy.", "Dạ, hạn chế lớn nhất là 24 cặp không độc lập vì các tập test lồng nhau và ba cách train ở 90/10 dùng chung tập test, nên p có thể nhỏ hơn thực tế. "
          "Ghép theo cấu hình cũng làm mất thông tin từng ngày. Nhóm đã tính thêm DM-HAC theo ngày; kết quả cho thấy p phụ thuộc nhiều vào đơn vị ghép, nên nhóm chỉ coi iTransformer là nhỉnh hơn, chưa khẳng định vượt trội ạ.")


def part_notes(r: Report) -> None:
    r.heading("9. Điểm cần nhóm thống nhất", new_page=True)
    r.table("Chỗ lệch phát hiện khi tổng hợp", ["Vấn đề", "Ảnh hưởng", "Đề xuất"], [
        ["Vĩ chạy lại iTransformer FS02 và một phần FS04 Direct (commit 430d395). `reports/benchmark/` chưa cập nhật", "90/10 FS02 Residual: benchmark 0,09409, bản mới 0,08867. Bảng 7×7 và slide 22, 23, 24 dùng số cũ", "Quân tính lại benchmark; Vĩ báo lý do chạy lại"],
        ["Vĩ giữ FS06 riêng vì mã SHA-256 khác; benchmark kết luận hai mã chỉ khác kiểu xuống dòng", "Có gộp FS06 hay không", "Nhóm chốt một cách. Báo cáo này gộp, theo benchmark"],
        ["PP4 tính DA bỏ 2 phiên giá không đổi", "DA lệch tối đa 0,4 điểm so với bốn bạn", "Dùng chung một công thức"],
        ["LSTM, GRU, Ridge của PP1 chỉ có seed 42", "Không so công bằng với các mô hình 5 seed", "Ghi chú rõ hoặc chạy thêm 4 seed"],
        ["p Granger trên slide 5 chưa có file nguồn", "Không dẫn được nguồn", "Dùng bảng ở mục 5 hoặc Khoa gửi file"],
    ], [6.2, 5.8, 5], left_cols=3, size=9)
    r.table("Việc nên làm trước khi nộp lại", ["Việc", "Ưu tiên"], [
        ["Gửi thầy Hình 2, Bảng Wilcoxon theo bộ (mục 3.3) và câu đính chính", "1"],
        ["Thay bảng gom chung trên slide bằng ba bảng: Residual–Direct, SA–TPE, mô hình so với Naive", "1"],
        ["Cập nhật slide 22, 23, 24 theo số iTransformer mới", "1"],
        ["Chạy thêm bộ Copper + Al + Tin để tách riêng đóng góp của Nhôm, Thiếc", "2"],
        ["Chạy TPE với nhiều lượt thử hơn hoặc validation nhiều đoạn để giảm việc khớp quá mức validation", "2"],
    ], [14.5, 2.5], left_cols=1, size=9)
    r.heading("Nguồn số liệu", 2)
    r.bullets(["Dự báo từng ngày: `reports/baselines/`, `reports/tpe_lstm/fs01`–`fs06`, `reports/itransformer/tables/fs01_full_run`–`fs06_full_run`, `reports/walk_forward_lstm/predictions/`, `reports/hybrid_arima_gru/`.",
               "Bảng đã tính: `reports/evaluation/grouped_comparison/tables/`. Hình: `figures/`. Script và cách chạy lại: `README.md` cùng thư mục.",
               "Số trên slide 16, 23 và p Granger cũ: bản PDF 29 trang đã nộp. Bản Canva hôm trình bày chưa đối chiếu."])


def main() -> None:
    r = Report()
    for part in (summary, design, part_residual, part_tpe, part_methods, part_features, part_strategy, part_holm, part_pairing, part_notes):
        part(r)
    add_appendices(r)
    r.save(TARGET)


if __name__ == "__main__":
    main()
