"""Tính các bảng so sánh tách nhóm và kiểm định để trả lời góp ý của thầy. Ghi ra tables/."""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import wilcoxon
from statsmodels.stats.multitest import multipletests
from statsmodels.tsa.stattools import grangercausalitytests

from load_predictions import (CONTEXTS, FS_LIST, KEYS, METRICS, OUT, REPORTS, ROOT, add_naive, in_contexts,
                              load_all, metric_table)

ALPHA = 0.05
CU_FS = ["FS01", "FS02", "FS04", "FS06"]  # 4 bộ có Copper, đúng phạm vi bảng 24 cấu hình của slide
PAIR_KEYS = ["fs", "ratio", "scheme"]
TRAIN_END = "2023-12-06"  # hết đoạn train chung của EDA chính thức, không lấn val và test
GRANGER_LAGS = [1, 2, 5, 10]


def holm(p: pd.Series) -> np.ndarray:
    return multipletests(p, method="holm")[1]


def wilcoxon_p(diff: pd.Series) -> float:
    return float(wilcoxon(diff, zero_method="wilcox", alternative="two-sided").pvalue)


def dm_hac(diff: pd.Series) -> tuple[float, float]:
    """Diebold–Mariano cho dự báo 1 bước, sai số Newey–West, độ trễ 4(n/100)^(2/9)."""
    x = diff.to_numpy()
    lag = int(np.floor(4 * (len(x) / 100) ** (2 / 9)))
    fit = sm.OLS(x, np.ones(len(x))).fit(cov_type="HAC", cov_kwds={"maxlags": lag, "use_correction": True})
    return float(fit.tvalues[0]), float(fit.pvalues[0])


def save(df: pd.DataFrame, name: str) -> pd.DataFrame:
    df.to_csv(OUT / f"{name}.csv", index=False, encoding="utf-8")
    return df


def seed_mean(metrics: pd.DataFrame) -> pd.DataFrame:
    """Trung bình qua seed, giữ từng FS và bối cảnh."""
    keys = ["method", "objective", *PAIR_KEYS]
    return metrics.groupby(keys)[METRICS].mean().join(metrics.groupby(keys).size().rename("n_seeds")).reset_index()


def compare(a: pd.DataFrame, b: pd.DataFrame, keys: list[str]) -> pd.DataFrame:
    """Ghép a và b theo keys, cột _a, _b cho từng chỉ số."""
    j = a[keys + METRICS].merge(b[keys + METRICS], on=keys, suffixes=("_a", "_b"), validate="one_to_one")
    return j


def residual_vs_direct(m: pd.DataFrame) -> None:
    pairs = [("LSTM", "LSTM", "LSTM"), ("GRU", "GRU", "GRU"), ("SA-LSTM", "SA-LSTM", "SA-LSTM"),
             ("TPE-LSTM", "TPE-LSTM", "TPE-LSTM"), ("iTransformer", "iTransformer", "iTransformer"),
             ("Hybrid ARIMA-GRU", "GRU (PP5)", "Hybrid ARIMA-GRU"), ("WF Expanding", "WF Expanding", "WF Expanding"),
             ("WF Rolling", "WF Rolling", "WF Rolling")]
    by_fs, summary = [], []
    for label, direct, residual in pairs:
        walk = label.startswith("WF")
        base = m[m["scheme"].eq("walk_forward_40") & m["ratio"].eq(0.9) & m["seed"].eq(42)] if walk else in_contexts(m)
        j = compare(base[(base["method"] == direct) & (base["objective"] == "direct")],
                    base[(base["method"] == residual) & (base["objective"] == "residual")], [*PAIR_KEYS, "seed"])
        j.insert(0, "label", label)
        by_fs.append(j.groupby(["label", "fs"]).mean(numeric_only=True).drop(columns=["ratio", "seed"]).reset_index())
        row = {"label": label, "n_pairs": len(j), "seeds": j["seed"].nunique(),
               "contexts": j[["ratio", "scheme"]].drop_duplicates().shape[0]}
        for c in METRICS:
            better = j[f"{c}_b"] > j[f"{c}_a"] if c in ("R2", "DA") else j[f"{c}_b"] < j[f"{c}_a"]
            row |= {f"{c}_direct": j[f"{c}_a"].mean(), f"{c}_residual": j[f"{c}_b"].mean(), f"{c}_res_wins": int(better.sum())}
        row["p_wilcoxon_MAE"] = wilcoxon_p(j["MAE_b"] - j["MAE_a"])
        summary.append(row)
    s = pd.DataFrame(summary)
    s["p_holm_MAE"] = holm(s["p_wilcoxon_MAE"])
    save(s, "g1_residual_vs_direct_summary")
    save(pd.concat(by_fs, ignore_index=True), "g1_residual_vs_direct_by_fs")


def sa_vs_tpe(m: pd.DataFrame, preds: pd.DataFrame) -> None:
    runs = compare(m[m["method"] == "SA-LSTM"], m[m["method"] == "TPE-LSTM"], ["objective", *PAIR_KEYS, "seed"])
    detail = runs.groupby(["objective", *PAIR_KEYS])
    cells = detail.mean(numeric_only=True).drop(columns="seed").reset_index()
    for c in METRICS:
        sign = -1 if c in ("R2", "DA") else 1
        wins = (sign * (runs[f"{c}_b"] - runs[f"{c}_a"]) < 0).groupby([runs[k] for k in ["objective", *PAIR_KEYS]]).sum()
        cells = cells.merge(wins.rename(f"{c}_tpe_seed_wins").reset_index(), on=["objective", *PAIR_KEYS])
        cells[f"{c}_tpe_better"] = sign * (cells[f"{c}_b"] - cells[f"{c}_a"]) < 0
    cells["MAE_change_pct"] = (cells["MAE_b"] / cells["MAE_a"] - 1) * 100
    save(cells, "g2_sa_vs_tpe_cells")

    rows = []
    for (obj, fs), g in runs.groupby(["objective", "fs"]):
        c = cells[(cells["objective"] == obj) & (cells["fs"] == fs)]
        diff = g["MAE_b"] - g["MAE_a"]
        rows.append({"objective": obj, "fs": fs, "MAE_SA": g["MAE_a"].mean(), "MAE_TPE": g["MAE_b"].mean(),
                     "median_diff": diff.median(), "std_SA": g["MAE_a"].std(), "std_TPE": g["MAE_b"].std(),
                     "ctx_wins": int(c["MAE_tpe_better"].sum()), "run_wins": int((diff < 0).sum()), "n": len(g),
                     "p": wilcoxon_p(diff)})
    w = pd.DataFrame(rows)
    w["p_holm"] = w.groupby("objective")["p"].transform(holm)
    w["verdict"] = np.where(w["p_holm"] >= ALPHA, "Chưa rõ", np.where(w["median_diff"] < 0, "TPE tốt hơn", "SA tốt hơn"))
    save(w, "g2_sa_vs_tpe_wilcoxon_by_fs")

    count = [{"objective": o, "metric": c, "fs": fs, "ctx_wins": int(g[f"{c}_tpe_better"].sum())}
             for (o, fs), g in cells.groupby(["objective", "fs"]) for c in METRICS]
    save(pd.DataFrame(count), "g2_sa_vs_tpe_win_counts")
    by_ctx = [{"objective": o, "ratio": r, "scheme": s, "fs_wins": int(g["MAE_tpe_better"].sum())}
              for (o, r, s), g in cells.groupby(["objective", "ratio", "scheme"])]
    save(pd.DataFrame(by_ctx), "g2_sa_vs_tpe_by_context")
    overall = []
    for obj, g in runs.groupby("objective"):
        for c in METRICS:
            diff = g[f"{c}_b"] - g[f"{c}_a"]
            sign = -1 if c in ("R2", "DA") else 1
            overall.append({"objective": obj, "metric": c, "mean_SA": g[f"{c}_a"].mean(), "mean_TPE": g[f"{c}_b"].mean(),
                            "median_SA": g[f"{c}_a"].median(), "median_TPE": g[f"{c}_b"].median(),
                            "tpe_run_wins": int((sign * diff < 0).sum()), "n": len(g), "p": wilcoxon_p(diff)})
    save(pd.DataFrame(overall), "g2_sa_vs_tpe_overall")

    d = preds[preds["method"].isin(["SA-LSTM", "TPE-LSTM"]) & preds["ratio"].eq(0.8)]
    loss = d.assign(loss=(d["pred"] - d["actual"]).abs()).groupby(["objective", "fs", "method", "Date"])["loss"].mean()
    loss = loss.unstack("method").reset_index()
    rows = []
    for (obj, fs), g in loss.sort_values("Date").groupby(["objective", "fs"]):
        if g.isna().any().any():
            raise ValueError("SA và TPE lệch ngày")
        diff = g["TPE-LSTM"] - g["SA-LSTM"]
        t, p = dm_hac(diff)
        rows.append({"objective": obj, "fs": fs, "n_days": len(g), "mean_diff": diff.mean(),
                     "days_tpe_better": int((diff < 0).sum()), "dm": t, "p": p})
    day = pd.DataFrame(rows)
    day["p_holm"] = day.groupby("objective")["p"].transform(holm)
    day["verdict"] = np.where(day["p_holm"] >= ALPHA, "Chưa rõ", np.where(day["mean_diff"] < 0, "TPE tốt hơn", "SA tốt hơn"))
    save(day, "g2_sa_vs_tpe_daily_dm_80_20")


def search_quality(m: pd.DataFrame) -> None:
    s = pd.concat([pd.read_csv(p) for p in sorted((REPORTS / "tpe_lstm").glob("fs0*/search_comparison.csv"))])
    v = s.pivot_table(index=["forecast_mode", "feature_set", "seed"], columns="method",
                      values=["best_val_mse_scaled", "search_wall_seconds"])
    base = m[m["ratio"].eq(0.8) & m["scheme"].eq("expanding") & m["method"].isin(["SA-LSTM", "TPE-LSTM"])]
    test = base.pivot_table(index=["objective", "fs", "seed"], columns="method", values="MAE")
    rows, points = [], []
    for obj, g in v.groupby(level=0):
        val = g["best_val_mse_scaled"]
        val_gain = val["tpe_lstm"] / val["sa_lstm_v22"] - 1
        t = test.loc[obj]
        test_gain = t["TPE-LSTM"] / t["SA-LSTM"] - 1
        val_gain.index = val_gain.index.droplevel(0).set_names(["fs", "seed"])
        both = pd.concat({"val": val_gain, "test": test_gain}, axis=1).dropna()
        points.append(both.reset_index().assign(objective=obj))
        wall = g["search_wall_seconds"]
        rows.append({"objective": obj, "n": len(both), "tpe_val_wins": int((both["val"] < 0).sum()),
                     "tpe_test_wins": int((both["test"] < 0).sum()),
                     "val_better_and_test_better": int(((both["val"] < 0) & (both["test"] < 0)).sum()),
                     "p_val": wilcoxon_p(val["tpe_lstm"] - val["sa_lstm_v22"]),
                     "p_test": wilcoxon_p(t["TPE-LSTM"] - t["SA-LSTM"]),
                     "median_val_change_pct": both["val"].median() * 100, "median_test_change_pct": both["test"].median() * 100,
                     "spearman_val_test": both["val"].corr(both["test"], method="spearman"),
                     "wall_SA": wall["sa_lstm_v22"].mean(), "wall_TPE": wall["tpe_lstm"].mean()})
    save(pd.DataFrame(rows), "g2_search_quality")
    save(pd.concat(points), "g2_search_points")


def methods_by_context(m: pd.DataFrame) -> None:
    keep = m[m["objective"].isin(["residual", "naive"])]
    sm_ = seed_mean(keep)
    wf = sm_["scheme"].eq("walk_forward_40")
    expanding = sm_["scheme"].eq("expanding") & sm_["ratio"].isin([0.8, 0.9, 0.925, 0.95])
    save(sm_[(wf & sm_["ratio"].isin([0.8, 0.9])) | expanding], "g3_methods_residual_cells")
    naive = sm_[sm_["method"] == "Naive"][["fs", "ratio", "scheme", "MAE"]].rename(columns={"MAE": "naive"})
    six = in_contexts(sm_[sm_["method"] != "Naive"]).merge(naive, on=PAIR_KEYS)
    six["beats"] = six["MAE"] < six["naive"]
    agg = six.groupby("method").agg(MAE=("MAE", "mean"), RMSE=("RMSE", "mean"), MSE=("MSE", "mean"), MAPE=("MAPE", "mean"),
                                    R2=("R2", "mean"), DA=("DA", "mean"), beats_naive=("beats", "sum"), n=("beats", "size"),
                                    seeds=("n_seeds", "max")).reset_index()
    nv = in_contexts(sm_[sm_["method"] == "Naive"])[METRICS].mean().to_dict()
    agg = pd.concat([agg, pd.DataFrame([{"method": "Naive", **nv, "n": 36}])], ignore_index=True)
    save(agg.sort_values("MAE"), "g3_methods_residual_36cfg")


def feature_sets(m: pd.DataFrame) -> None:
    sm_ = in_contexts(seed_mean(m[m["objective"] == "residual"]))
    save(sm_.groupby(["method", "fs"])[METRICS].mean().reset_index(), "g4_feature_sets_by_method")
    r = in_contexts(m[m["objective"] == "residual"])
    d = in_contexts(m[m["objective"] == "direct"])
    rows = []
    for obj, data in (("residual", r), ("direct", d)):
        for a, b, what in (("FS03", "FS02", "thêm Copper vào WTI, Gold, Silver"),
                           ("FS05", "FS04", "thêm Copper vào Al, Tin, Silver, Gold"),
                           ("FS01", "FS06", "thêm Al, Tin, WTI vào Copper"),
                           ("FS02", "FS04", "thay WTI bằng Al, Tin")):
            for method, g in data.groupby("method"):
                keys = ["ratio", "scheme", "seed"]
                j = compare(g[g["fs"] == a], g[g["fs"] == b], keys)
                if j.empty:
                    continue
                diff = j["MAE_b"] - j["MAE_a"]
                rows.append({"objective": obj, "from": a, "to": b, "change": what, "method": method, "n": len(j),
                             "MAE_from": j["MAE_a"].mean(), "MAE_to": j["MAE_b"].mean(), "improved": int((diff < 0).sum()),
                             "median_diff": diff.median(), "p": wilcoxon_p(diff)})
    t = pd.DataFrame(rows)
    t["p_holm"] = t.groupby("objective")["p"].transform(holm)
    save(t, "g4_feature_set_pairs")


def train_strategies(m: pd.DataFrame) -> None:
    sm_ = in_contexts(seed_mean(m[m["objective"].isin(["residual", "naive"])]))
    s90 = sm_[sm_["ratio"] == 0.9]
    save(s90.groupby(["method", "scheme"])[METRICS].mean().reset_index(), "g5_train_strategy_90_10")
    e = sm_[sm_["scheme"] == "expanding"]
    save(e.groupby(["method", "ratio"])[METRICS].mean().reset_index(), "g5_split_ratio_expanding")


def wilcoxon_configs(m: pd.DataFrame, preds: pd.DataFrame) -> None:
    """Câu 2 và 3: Holm cho 7 phép của slide 23 và các cách ghép cặp khác nhau."""
    sm_ = in_contexts(seed_mean(m))
    ref = sm_[(sm_["method"] == "iTransformer") & (sm_["objective"] == "residual")]
    rivals = [("SA-LSTM", "residual"), ("Hybrid ARIMA-GRU", "residual"), ("TPE-LSTM", "residual"), ("GRU (PP5)", "direct"),
              ("TPE-LSTM", "direct"), ("SA-LSTM", "direct"), ("iTransformer", "direct")]
    rows = []
    for scope, fs_keep in (("24", CU_FS), ("36", FS_LIST)):
        part = []
        for method, obj in rivals:
            b = sm_[(sm_["method"] == method) & (sm_["objective"] == obj)]
            j = compare(ref, b, PAIR_KEYS)
            j = j[j["fs"].isin(fs_keep)]
            diff = j["MAE_a"] - j["MAE_b"]
            part.append({"n_configs": scope, "rival": method, "objective": obj, "n": len(j), "MAE_iT": j["MAE_a"].mean(),
                         "MAE_rival": j["MAE_b"].mean(), "wins": int((diff < 0).sum()), "p": wilcoxon_p(diff)})
        part = pd.DataFrame(part).sort_values("p")
        part["rank"] = range(1, len(part) + 1)
        part["holm_threshold"] = ALPHA / (len(part) - part["rank"] + 1)
        part["p_holm"] = holm(part["p"])
        rows.append(part)
    save(pd.concat(rows), "g6_holm_seven_tests")

    res = in_contexts(preds[preds["objective"] == "residual"])
    res = res.assign(loss=(res["pred"] - res["actual"]).abs())
    runs = in_contexts(m[m["objective"] == "residual"])
    out = []
    for rival in ("SA-LSTM", "Hybrid ARIMA-GRU", "TPE-LSTM"):
        for fs_keep, name in ((CU_FS, "24"), (FS_LIST, "36")):
            j = compare(ref, sm_[(sm_["method"] == rival) & (sm_["objective"] == "residual")], PAIR_KEYS)
            x = j[j["fs"].isin(fs_keep)]
            diff = x["MAE_a"] - x["MAE_b"]
            out.append({"rival": rival, "way": f"{name} cấu hình", "n": len(x), "mean_diff": diff.mean(), "p": wilcoxon_p(diff)})
        j = compare(runs[runs["method"] == "iTransformer"], runs[runs["method"] == rival], [*PAIR_KEYS, "seed"])
        x = j[j["fs"].isin(CU_FS)]
        diff = x["MAE_a"] - x["MAE_b"]
        out.append({"rival": rival, "way": "24 cấu hình × 5 seed", "n": len(x), "mean_diff": diff.mean(), "p": wilcoxon_p(diff)})
        per_fs = (j["MAE_a"] - j["MAE_b"]).groupby(j["fs"]).mean()
        out.append({"rival": rival, "way": "6 bộ đặc trưng", "n": 6, "mean_diff": per_fs.mean(), "p": wilcoxon_p(per_fs)})
        day = res[res["ratio"].eq(0.8) & res["scheme"].eq("expanding") & res["method"].isin(["iTransformer", rival])]
        for fs_keep, name in ((CU_FS, "4 bộ có Copper"), (FS_LIST, "6 bộ")):
            g = day[day["fs"].isin(fs_keep)].groupby(["Date", "method"])["loss"].mean().unstack().sort_index()
            diff = g["iTransformer"] - g[rival]
            out.append({"rival": rival, "way": f"theo ngày (80/20), {name}", "n": len(g), "mean_diff": diff.mean(), "p": dm_hac(diff)[1]})
    save(pd.DataFrame(out), "g6_pairing_ways")

    lens = res[(res["method"] == "SA-LSTM") & (res["seed"] == 41) & (res["fs"] == "FS01")].groupby(["ratio", "scheme"])["Date"].agg(["size", "min", "max"])
    lens = lens.reset_index().rename(columns={"size": "n_days", "min": "start", "max": "end"})
    save(lens, "g6_test_windows")


def granger() -> None:
    d = pd.read_csv(ROOT / "data/processed/dataset_9_commodities_daily.csv", encoding="utf-8-sig",
                    parse_dates=["Date"], index_col="Date").loc[:TRAIN_END]
    ret = d.pct_change().dropna()
    rows = []
    for x in ["Aluminium", "Tin", "WTI", "Gold", "Silver"]:
        for lag in GRANGER_LAGS:
            test = grangercausalitytests(ret[["Copper", x]], maxlag=[lag])
            stat, p = test[lag][0]["ssr_ftest"][:2]
            rows.append({"feature": x, "lag": lag, "n": len(ret), "f_stat": float(stat), "p": float(p)})
    t = pd.DataFrame(rows)
    t["p_fdr_bh"] = multipletests(t["p"], method="fdr_bh")[1]
    save(t, "g4_granger_train_only")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    preds = add_naive(load_all())
    m = metric_table(preds)
    save(m, "metrics_by_seed_all_methods")
    residual_vs_direct(m)
    sa_vs_tpe(m, preds)
    search_quality(m)
    methods_by_context(m)
    feature_sets(m)
    train_strategies(m)
    wilcoxon_configs(m, preds)
    granger()
    assert len(CONTEXTS) == 6 and set(KEYS) <= set(m.columns)


if __name__ == "__main__":
    main()
