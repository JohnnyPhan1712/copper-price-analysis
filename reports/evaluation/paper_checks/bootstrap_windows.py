"""Khoảng bất định theo từng cửa sổ test và số tham số mô hình (bổ sung theo bản phản biện, 2026-12-11).

Ghi vào thư mục này:
- window_mae_by_method.csv: MAE Residual trung bình 6 FS x 5 seed theo 6 bối cảnh; thêm iTransformer FS01 và TB 5 bộ nhiều biến.
- bootstrap_diff_ci.csv: chênh MAE (A - B) theo ngày và khoảng tin cậy 95% bằng bootstrap khối vòng.
- model_params.csv: số tham số tính theo công thức Keras từ code kiến trúc trong notebook.

Cách tính chênh lệch: với mỗi ngày test, lấy |sai số| trung bình 5 seed và 6 FS của từng phương pháp,
d_t = |e_A,t| - |e_B,t|. Trung bình d_t bằng hiệu hai MAE trong bảng. Bootstrap khối vòng (khối 10 phiên,
10 000 lần) giữ tự tương quan ngắn hạn của d_t. Mỗi bối cảnh dùng một cửa sổ test; các cửa sổ lồng nhau
nên sáu khoảng không độc lập với nhau.

Chạy: python reports/evaluation/paper_checks/bootstrap_windows.py (từ gốc dự án).
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "reports/evaluation/grouped_comparison"))
from load_predictions import CONTEXTS, in_contexts, load_all  # noqa: E402

BLOCK, N_BOOT, RNG_SEED = 10, 10_000, 2026
SEEDS = range(41, 46)
FIVE_SEED = ["iTransformer", "SA-LSTM", "TPE-LSTM", "Hybrid ARIMA-GRU"]
PAIRS = [  # (A, B, mục tiêu): chênh = MAE_A - MAE_B, âm là A tốt hơn
    ("TPE-LSTM", "SA-LSTM", "residual"), ("TPE-LSTM", "SA-LSTM", "direct"),
    ("iTransformer", "SA-LSTM", "residual"), ("iTransformer", "TPE-LSTM", "residual"),
    ("iTransformer", "Hybrid ARIMA-GRU", "residual"), ("iTransformer", "Naive", "residual"),
]


def circular_block_ci(d: np.ndarray, rng: np.random.Generator) -> tuple[float, float]:
    n = len(d)
    k = int(np.ceil(n / BLOCK))
    starts = rng.integers(0, n, size=(N_BOOT, k))
    idx = (starts[:, :, None] + np.arange(BLOCK)) % n
    means = d[idx.reshape(N_BOOT, -1)[:, :n]].mean(axis=1)
    return tuple(np.percentile(means, [2.5, 97.5]))


def daily_abs_error(p: pd.DataFrame, method: str, objective: str, ratio: float, scheme: str) -> pd.Series:
    if method == "Naive":  # Naive không phụ thuộc seed hay FS
        d = p[(p["method"] == "SA-LSTM") & (p["objective"] == "residual") & (p["seed"] == 41)
              & (p["fs"] == "FS01") & (p["ratio"] == ratio) & (p["scheme"] == scheme)]
        return (d["prev"] - d["actual"]).abs().set_axis(d["Date"]).sort_index()
    obj = "residual" if method == "Hybrid ARIMA-GRU" else objective
    d = p[(p["method"] == method) & (p["objective"] == obj) & (p["ratio"] == ratio) & (p["scheme"] == scheme)]
    assert d["seed"].nunique() == 5 and d["fs"].nunique() == 6, (method, ratio, scheme)
    return (d["pred"] - d["actual"]).abs().groupby(d["Date"]).mean().sort_index()


def lstm(units_in: int, units: int) -> int:
    return 4 * (units * (units_in + units) + units)


def gru(units_in: int, units: int) -> int:  # Keras mặc định reset_after=True
    return 3 * (units * (units_in + units) + 2 * units)


def dense(a: int, b: int) -> int:
    return a * b + b


def itransformer(k: int) -> int:
    mha = 4 * dense(48, 48)  # Q, K, V, output với 4 head x key_dim 12
    block = mha + 2 * 2 * 48 + dense(48, 96) + dense(96, 48)
    return dense(22, 48) + 2 * block + dense(48 * k, 32) + dense(32, 1)


def params() -> pd.DataFrame:
    paper = lambda k: lstm(k, 39) + lstm(39, 111) + dense(111, 32) + dense(32, 1)
    nonsa_gru = lambda k: gru(k, 64) + gru(64, 32) + dense(32, 16) + dense(16, 1)
    # tự kiểm với số đã ghi trong báo cáo (Mục IV-A): SA-LSTM 77 369 (K=3) và 77 681 (K=5); GRU 22.8k-23.6k
    assert paper(3) == 77_369 and paper(5) == 77_681 and 22_800 <= nonsa_gru(1) and nonsa_gru(5) <= 23_600
    rows = [{"method": "iTransformer", "K_min": 1, "K_max": 5, "params_min": itransformer(1), "params_max": itransformer(5)},
            {"method": "GRU (Non-SA, Hybrid)", "K_min": 1, "K_max": 5, "params_min": nonsa_gru(1), "params_max": nonsa_gru(5)},
            {"method": "Paper SA-LSTM", "K_min": 1, "K_max": 5, "params_min": paper(1), "params_max": paper(5)}]
    counts = {"SA-LSTM": [], "TPE-LSTM": []}
    names = {"sa_lstm_v22": "SA-LSTM", "tpe_lstm": "TPE-LSTM"}
    for f in sorted((ROOT / "reports/tpe_lstm").glob("fs0*/final_model_recipes.json")):
        for r in json.loads(f.read_text(encoding="utf-8")):
            k, h = len(r["features"]), r["hp"]
            counts[names[r["method"]]].append(lstm(k, h["units_1"]) + lstm(h["units_1"], h["units_2"])
                                              + dense(h["units_2"], 32) + dense(32, 1))
    for m, c in counts.items():
        rows.append({"method": f"{m} (PP2, HP khóa)", "K_min": 1, "K_max": 5, "params_min": min(c),
                     "params_max": max(c), "params_median": float(np.median(c)), "n_models": len(c)})
    return pd.DataFrame(rows)


def main() -> None:
    p = in_contexts(load_all())
    p = p[p["seed"].isin(SEEDS) | p["method"].isin(["LSTM", "GRU", "Ridge"])]
    tables = ROOT / "reports/evaluation/grouped_comparison/tables"
    cells = pd.read_csv(tables / "g3_methods_residual_cells.csv")
    strategy = pd.read_csv(tables / "g5_train_strategy_90_10.csv")
    rng = np.random.default_rng(RNG_SEED)

    mae_rows, ci_rows = [], []
    for ratio, scheme in CONTEXTS:
        row = {"ratio": ratio, "scheme": scheme}
        for m in ["Naive", *FIVE_SEED]:
            row[m] = daily_abs_error(p, m, "residual", ratio, scheme).mean()
            # tự kiểm: khớp bảng nhóm (Expanding: TB 6 FS của bảng ô; Rolling/Recency: bảng chiến lược 90/10)
            if scheme == "expanding":
                ref = cells[(cells["method"] == m) & (cells["ratio"] == ratio)]["MAE"].mean()
            else:
                ref = strategy[(strategy["method"] == m) & (strategy["scheme"] == scheme)]["MAE"].item()
            assert abs(row[m] - ref) < 1e-9, (m, ratio, scheme, row[m], ref)
        it = p[(p["method"] == "iTransformer") & (p["objective"] == "residual") & (p["ratio"] == ratio) & (p["scheme"] == scheme)]
        it_fs = (it["pred"] - it["actual"]).abs().groupby(it["fs"]).mean()
        row["iT_FS01"], row["iT_multi_mean"] = it_fs["FS01"], it_fs.drop("FS01").mean()
        row["n_days"] = len(daily_abs_error(p, "Naive", "residual", ratio, scheme))
        mae_rows.append(row)

        for a, b, obj in PAIRS:
            ea, eb = daily_abs_error(p, a, obj, ratio, scheme), daily_abs_error(p, b, obj, ratio, scheme)
            assert ea.index.equals(eb.index), (a, b, ratio, scheme)
            d = (ea - eb).to_numpy()
            lo, hi = circular_block_ci(d, rng)
            ci_rows.append({"A": a, "B": b, "objective": obj, "ratio": ratio, "scheme": scheme, "n_days": len(d),
                            "mean_diff": d.mean(), "ci_low": lo, "ci_high": hi,
                            "excludes_zero": bool(hi < 0 or lo > 0)})

    pd.DataFrame(mae_rows).to_csv(HERE / "window_mae_by_method.csv", index=False)
    pd.DataFrame(ci_rows).to_csv(HERE / "bootstrap_diff_ci.csv", index=False)
    params().to_csv(HERE / "model_params.csv", index=False)
    for f in ["window_mae_by_method", "bootstrap_diff_ci", "model_params"]:
        print(f"\n== {f}\n", pd.read_csv(HERE / f"{f}.csv").to_string(index=False))


if __name__ == "__main__":
    main()
