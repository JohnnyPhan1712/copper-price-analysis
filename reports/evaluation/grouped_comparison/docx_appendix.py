"""Phụ lục: mỗi chỉ số một bảng riêng, không gộp."""
import pandas as pd

from docx_helpers import GOOD_FILL, Report, vi
from load_predictions import CONTEXTS, FS_LIST, OUT

METRIC_FORMAT = {"MAE": ("MAE (USD/lb)", 5), "RMSE": ("RMSE (USD/lb)", 5), "MSE": ("MSE", 5), "MAPE": ("MAPE (%)", 3), "R2": ("R²", 4), "DA": ("DA (%)", 2)}
HIGHER_BETTER = {"R2", "DA"}
CTX = ["80/20 Exp.", "90/10 Exp.", "90/10 Roll.", "90/10 Rec.", "92,5/7,5 Exp.", "95/5 Exp."]
METHODS = ["Naive", "LSTM", "GRU", "Ridge", "SA-LSTM", "TPE-LSTM", "iTransformer", "Hybrid ARIMA-GRU", "WF Expanding", "WF Rolling"]
RATIOS = {0.8: "80/20", 0.9: "90/10", 0.925: "92,5/7,5", 0.95: "95/5"}


def read(name: str) -> pd.DataFrame:
    return pd.read_csv(OUT / f"{name}.csv")


def appendix_residual(r: Report) -> None:
    d = read("g1_residual_vs_direct_by_fs").set_index(["label", "fs"])
    labels = list(dict.fromkeys(d.index.get_level_values(0)))
    r.heading("Phụ lục A. Direct và Residual theo bộ đặc trưng, từng chỉ số", new_page=True)
    for m, (name, digits) in METRIC_FORMAT.items():
        rows = []
        for label in labels:
            for kind, col in (("Direct", f"{m}_a"), ("Residual", f"{m}_b")):
                rows.append([label, kind, *[vi(d.loc[(label, fs), col], digits) for fs in FS_LIST]])

        def best(i: int, j: int, m: str = m) -> bool:
            if j < 2:
                return False
            x = d.loc[(labels[i // 2], FS_LIST[j - 2])]
            residual_better = x[f"{m}_b"] > x[f"{m}_a"] if m in HIGHER_BETTER else x[f"{m}_b"] < x[f"{m}_a"]
            return bool(residual_better) == (i % 2 == 1)

        r.table(f"{name}: Direct và Residual theo bộ đặc trưng (tốt hơn tô xanh)", ["Mô hình", "Mục tiêu", *FS_LIST], rows, [3.6, 2, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9],
                fill=lambda i, j, b=best: GOOD_FILL if b(i, j) else None, left_cols=2, size=8)


def appendix_sa_tpe(r: Report) -> None:
    cells = read("g2_sa_vs_tpe_cells")
    r.heading("Phụ lục B. SA và TPE, từng chỉ số", new_page=True)
    r.para("MAE đã có ở mục 3.1. Mỗi ô là trung bình 5 seed.")
    for obj, title in (("residual", "Residual"), ("direct", "Direct")):
        p = cells[cells["objective"] == obj].set_index(["fs", "ratio", "scheme"])
        for m in ("RMSE", "MSE", "MAPE", "R2", "DA"):
            name, digits = METRIC_FORMAT[m]
            rows = [[fs, k, *[vi(p.loc[(fs, *c), f"{m}_{col}"], digits) for c in CONTEXTS]] for fs in FS_LIST for k, col in (("SA", "a"), ("TPE", "b"))]

            def best(i: int, j: int, m: str = m, p: pd.DataFrame = p) -> bool:
                return j >= 2 and bool(p.loc[(FS_LIST[i // 2], *CONTEXTS[j - 2]), f"{m}_tpe_better"]) == (i % 2 == 1)

            r.table(f"{name} {title}: SA và TPE (tốt hơn tô xanh)", ["Bộ", "Cách dò", *CTX], rows, [1.4, 1.6, 2.3, 2.3, 2.3, 2.3, 2.5, 2.3],
                    fill=lambda i, j, b=best: GOOD_FILL if b(i, j) else None, left_cols=2, size=8)


def appendix_methods(r: Report) -> None:
    d = read("g3_methods_residual_cells")
    r.heading("Phụ lục C. Các mô hình Residual, từng chỉ số và từng tỷ lệ chia", new_page=True)
    r.para("Expanding; WF là walk-forward train lại mỗi 40 phiên, chỉ có ở 80/20 và 90/10. LSTM, GRU, Ridge: seed 42. Các mô hình còn lại: trung bình 5 seed. "
           "Ô tô xanh là tốt nhất trong cột, không tính Naive.")
    for m, (name, digits) in METRIC_FORMAT.items():
        for ratio, label in RATIOS.items():
            p = d[d["ratio"] == ratio].pivot(index="method", columns="fs", values=m)
            p = p.loc[[x for x in METHODS if x in p.index]]
            p["mean"] = p[FS_LIST].mean(axis=1)
            models = p.drop(index="Naive")
            best = models.max() if m in HIGHER_BETTER else models.min()
            rows = [[x, *[vi(v, digits) for v in p.loc[x]]] for x in p.index]
            r.table(f"{name} Residual, {label}", ["Mô hình", *FS_LIST, "TB 6 bộ"], rows, [3.6, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 2],
                    fill=lambda i, j, p=p, b=best: GOOD_FILL if j > 0 and i > 0 and p.iloc[i, j - 1] == b.iloc[j - 1] else None, size=8)


def add_appendices(r: Report) -> None:
    appendix_residual(r)
    appendix_sa_tpe(r)
    appendix_methods(r)
