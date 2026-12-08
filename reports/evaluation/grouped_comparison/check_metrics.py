"""Đối chiếu chỉ số tính lại với CSV của từng bạn. Dừng với lỗi nếu lệch quá ngưỡng."""
import pandas as pd

from load_predictions import FS_LIST, KEYS, REPORTS, load_all, metric_table

TOL = {"MAE": 1e-5, "RMSE": 1e-5, "MAPE": 1e-3, "R2": 2e-4, "DA": 1e-3}


def author_tables() -> dict[str, pd.DataFrame]:
    t = {}
    d = pd.read_csv(REPORTS / "baselines/nonsa_holdout_results.csv")
    parts = d["model"].str.rsplit("_", n=1)
    t["PP1"] = d.assign(method=parts.str[0].map({"lstm": "LSTM", "gru": "GRU", "ridge": "Ridge"}),
                        objective=parts.str[1], fs=d["feature_set"].str[:4]).rename(
        columns={"mae": "MAE", "rmse": "RMSE", "mape_pct": "MAPE", "r2": "R2"})
    d = pd.concat([pd.read_csv(p) for p in sorted((REPORTS / "tpe_lstm").glob("fs0*/metrics_by_run.csv"))])
    t["PP2"] = d.assign(method=d["method"].map({"sa_lstm_v22": "SA-LSTM", "tpe_lstm": "TPE-LSTM"}),
                        objective=d["forecast_mode"], fs=d["feature_set"]).rename(
        columns={"mae": "MAE", "rmse": "RMSE", "r2": "R2", "directional_accuracy_pct": "DA"})
    d = pd.read_csv(REPORTS / "itransformer/tables/metrics_by_seed_all_fs.csv", encoding="utf-8-sig")
    d = d[d["model"] != "naive"]
    t["PP3"] = d.assign(method="iTransformer", objective=d["model"].str.split("_").str[1],
                        fs=d["feature_set"].str[:4], seed=d["seed"].astype(int)).rename(
        columns={"mae": "MAE", "rmse": "RMSE", "mape_pct": "MAPE", "r2": "R2", "directional_accuracy_pct": "DA"})
    d = pd.read_csv(REPORTS / "walk_forward_lstm/metrics/phase2d_full_6fs_multiseed_metrics.csv")
    names = {"expanding_window": "WF Expanding", "rolling_window": "WF Rolling"}
    t["PP4"] = d.assign(method=d["strategy"].map(names), objective="residual", scheme="walk_forward_40",
                        fs=d["feature_set"].replace({"FEATURES_4": "FS02", "FEATURES_3": "FS03"}).str[:4]).rename(
        columns={"MAPE_pct": "MAPE", "DA_pct": "DA"})
    d = pd.read_csv(REPORTS / "walk_forward_lstm/metrics/benchmark_complete_metrics.csv")
    d = d[d["target_mode"].eq("direct") & d["strategy"].isin(names)]
    t["PP4 Direct"] = d.assign(method=d["strategy"].map(names), objective="direct", scheme="walk_forward_40", ratio=0.9, seed=42,
                               fs=d["feature_set"].replace({"FEATURES_4": "FS02", "FEATURES_3": "FS03"}).str[:4]).rename(
        columns={"MAPE_pct": "MAPE", "DA_pct": "DA"})
    d = pd.read_csv(REPORTS / "hybrid_arima_gru/results_by_seed.csv")
    d = d[d["FS"].str[:4].isin(FS_LIST) & (d["Scheme"] != "walk_forward_63")]
    t["PP5"] = d.assign(method=d["Mô hình"].replace({"GRU Direct": "GRU (PP5)"}),
                        objective=d["Mô hình"].map({"GRU Direct": "direct", "Hybrid ARIMA-GRU": "residual"}),
                        fs=d["FS"].str[:4], ratio=d["Split"].str.split("/").str[0].astype(float),
                        scheme=d["Scheme"], seed=d["Seed"].astype(float).astype(int)).rename(
        columns={"MAPE (%)": "MAPE", "DA (%)": "DA"})
    return t


def main() -> None:
    preds = load_all()
    mine = metric_table(preds)
    # PP4 bỏ các ngày giá không đổi khi tính DA; bốn phương pháp còn lại giữ
    no_zero_days = metric_table(preds[preds["actual"] != preds["prev"]])
    no_zero_days = mine.drop(columns="DA").merge(no_zero_days[KEYS + ["DA"]], on=KEYS)
    failed = False
    for name, author in author_tables().items():
        cols = [c for c in TOL if c in author]
        j = author[KEYS + cols].merge(no_zero_days if name.startswith("PP4") else mine, on=KEYS, suffixes=("_a", ""), how="left")
        missing = int(j["n"].isna().sum())
        diffs = {c: (j[f"{c}_a"] - j[c]).abs().max() for c in cols}
        bad = {c: float(v) for c, v in diffs.items() if not v <= TOL[c]}
        failed |= bool(bad) or missing > 0
        print(name, "dòng", len(j), "thiếu", missing, {c: f"{v:.1e}" for c, v in diffs.items()}, "LỆCH" if bad else "khớp")
    if failed:
        raise SystemExit("Có chỉ số không khớp")


if __name__ == "__main__":
    main()
