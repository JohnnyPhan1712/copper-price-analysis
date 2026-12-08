"""Gom dự báo từng ngày của 5 phương pháp về một bảng và tính chỉ số bằng một công thức chung."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
REPORTS = ROOT / "reports"
OUT = Path(__file__).resolve().parent / "tables"

FS_LIST = ["FS01", "FS02", "FS03", "FS04", "FS05", "FS06"]
CONTEXTS = [  # 6 bối cảnh chung của mọi phương pháp holdout
    (0.8, "expanding"), (0.9, "expanding"), (0.9, "rolling_756"),
    (0.9, "recency_weighted"), (0.925, "expanding"), (0.95, "expanding"),
]
KEYS = ["method", "objective", "fs", "ratio", "scheme", "seed"]
METRICS = ["MAE", "RMSE", "MSE", "MAPE", "R2", "DA"]
HYBRID_SEEDS = range(41, 46)


def copper_prices() -> pd.Series:
    """Giá đồng từ bộ dữ liệu chính."""
    data = pd.read_csv(ROOT / "data/processed/dataset_9_commodities_daily.csv",
                       encoding="utf-8-sig", parse_dates=["Date"], index_col="Date")
    return data["Copper"]


def load_pp1() -> pd.DataFrame:
    d = pd.read_csv(REPORTS / "baselines/nonsa_holdout_predictions.csv", parse_dates=["Date"])
    parts = d["model"].str.rsplit("_", n=1)
    names = {"lstm": "LSTM", "gru": "GRU", "ridge": "Ridge"}
    return d.assign(method=parts.str[0].map(names), objective=parts.str[1], fs=d["feature_set"].str[:4])


def load_pp2() -> pd.DataFrame:
    parts = [pd.read_csv(p, parse_dates=["Date"])
             for p in sorted((REPORTS / "tpe_lstm").glob("fs0*/test_predictions.csv"))]
    d = pd.concat(parts, ignore_index=True)
    names = {"sa_lstm_v22": "SA-LSTM", "tpe_lstm": "TPE-LSTM"}
    return d.assign(method=d["method"].map(names), objective=d["forecast_mode"], fs=d["feature_set"])


def load_pp3() -> pd.DataFrame:
    cols = ["Date", "feature_set", "ratio", "scheme", "model", "seed", "actual", "pred"]
    parts = [pd.read_csv(p, usecols=cols, parse_dates=["Date"])
             for p in sorted((REPORTS / "itransformer/tables").glob("fs0*_full_run/raw_predictions.csv"))]
    d = pd.concat(parts, ignore_index=True)
    d = d[d["model"] != "naive"].copy()
    return d.assign(method="iTransformer", objective=d["model"].str.split("_").str[1],
                    fs=d["feature_set"].str[:4], seed=d["seed"].astype(int))


def load_pp4() -> pd.DataFrame:
    fs_map = {"FEATURES_4": "FS02", "FEATURES_3": "FS03"}
    names = {"expanding_window": "WF Expanding", "rolling_window": "WF Rolling"}
    base = REPORTS / "walk_forward_lstm/predictions"
    parts = [pd.read_csv(base / f"phase2d_full_6fs_multiseed_predictions_{r}.csv", parse_dates=["Date"])
             for r in (80, 90)]
    residual = pd.concat(parts, ignore_index=True).assign(objective="residual")
    direct_parts = []
    for p in base.glob("pred_*.csv"):
        name = p.stem.removeprefix("pred_")
        if name.startswith("RESIDUAL") or name.split("__")[1] not in names:
            continue
        fs, strategy = name.split("__")
        direct_parts.append(pd.read_csv(p, parse_dates=["Date"]).assign(
            feature_set=fs, strategy=strategy, ratio=0.9, seed=42, objective="direct"))
    d = pd.concat([residual, *direct_parts], ignore_index=True)
    return d.assign(method=d["strategy"].map(names), scheme="walk_forward_40", pred=d["predicted"],
                    fs=d["feature_set"].replace(fs_map).str[:4])


def _hybrid_long(path: Path, fs: str, ratio: float, scheme: str) -> pd.DataFrame:
    w = pd.read_csv(path, parse_dates=["Date"])
    parts = []
    for seed in HYBRID_SEEDS:
        for col, method, objective in ((f"GRU Direct_s{seed}", "GRU (PP5)", "direct"),
                                       (f"Hybrid_s{seed}", "Hybrid ARIMA-GRU", "residual")):
            parts.append(pd.DataFrame({"Date": w["Date"], "actual": w["Actual"], "pred": w[col],
                                       "method": method, "objective": objective, "seed": seed}))
    return pd.concat(parts, ignore_index=True).assign(fs=fs, ratio=ratio, scheme=scheme)


def load_pp5() -> pd.DataFrame:
    parts = []
    for p in (REPORTS / "hybrid_arima_gru").glob("predictions_FS*.csv"):
        stem = p.stem.removeprefix("predictions_")
        ratio, scheme = next((r, s) for r, s in CONTEXTS if stem.endswith(f"_{r}_{s}"))
        parts.append(_hybrid_long(p, stem[:4], ratio, scheme))
    return pd.concat(parts, ignore_index=True)


def load_all() -> pd.DataFrame:
    cols = ["Date", *KEYS, "actual", "pred"]
    d = pd.concat([f()[cols] for f in (load_pp1, load_pp2, load_pp3, load_pp4, load_pp5)], ignore_index=True)
    copper = copper_prices()
    exact = d["Date"].map(copper)
    if (exact - d["actual"]).abs().max() > 1e-5:
        raise ValueError("Giá thật trong dự báo khác bộ dữ liệu chính")
    d["actual"] = exact  # bản float32 của một số bạn làm ngày giá không đổi bị tính là có đổi
    d["prev"] = d["Date"].map(copper.shift(1))
    if d[["actual", "pred", "prev"]].isna().any().any():
        raise ValueError("Dự báo thiếu giá trị")
    return d


def add_naive(preds: pd.DataFrame) -> pd.DataFrame:
    """Naive: một dòng cho mỗi FS và bối cảnh, lấy ngày từ SA-LSTM Residual seed 41."""
    one = preds[(preds["method"] == "SA-LSTM") & (preds["objective"] == "residual") & (preds["seed"] == 41)]
    naive = one.assign(method="Naive", objective="naive", seed=0, pred=one["prev"])
    return pd.concat([preds, naive], ignore_index=True)


def metric_table(preds: pd.DataFrame) -> pd.DataFrame:
    d = preds.assign(e=preds["pred"] - preds["actual"])
    d["abs"] = d["e"].abs()
    d["sq"] = d["e"] ** 2
    d["ape"] = d["abs"] / d["actual"].abs() * 100
    d["hit"] = (np.sign(d["pred"] - d["prev"]) == np.sign(d["actual"] - d["prev"])) * 100.0
    g = d.groupby(KEYS)
    m = g.agg(n=("abs", "size"), MAE=("abs", "mean"), MSE=("sq", "mean"), MAPE=("ape", "mean"),
              DA=("hit", "mean"), sse=("sq", "sum"), var=("actual", lambda s: ((s - s.mean()) ** 2).sum()))
    m["RMSE"] = np.sqrt(m["MSE"])
    m["R2"] = 1 - m["sse"] / m["var"]
    m = m.drop(columns=["sse", "var"]).reset_index()
    m.loc[m["objective"] == "naive", "DA"] = np.nan  # Naive không đoán chiều
    return m


def in_contexts(d: pd.DataFrame) -> pd.DataFrame:
    """Chỉ giữ 6 bối cảnh chung."""
    return d[pd.MultiIndex.from_frame(d[["ratio", "scheme"]]).isin(CONTEXTS)]
