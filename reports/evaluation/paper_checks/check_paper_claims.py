"""Kiểm tra bổ sung cho báo cáo LaTeX theo bản phản biện (2026-12-08).

Ghi ba bảng vào thư mục này:
- date_gaps_detail.csv: các khoảng trống >= 6 ngày sau khi ghép 9 chuỗi, số phiên Copper bị mất, chuỗi gây mất ngày.
- copper_sessions_dropped_by_segment.csv: số phiên Copper bị bỏ khi ghép, theo đoạn EDA/train, trước test, test.
- test_window_direction.csv: tỷ lệ phiên tăng giá Copper trong từng tập test (mốc so DA).
- sa_tpe_paired_median.csv: trung vị hiệu ghép cặp MAE (TPE - SA) trên 180 lượt, cùng định nghĩa với dòng từng FS.

Chạy: python reports/evaluation/paper_checks/check_paper_claims.py (từ gốc dự án).
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
NAMES = ["Copper", "Aluminium", "Nickel", "Tin", "Iron_Ore_62", "Silver", "Gold", "WTI", "Brent"]
FILES = ["01_copper", "02_aluminium", "03_nickel", "04_tin", "05_iron_ore_62", "06_silver", "07_gold", "08_wti", "09_brent"]
FS_SERIES = ["Copper", "Aluminium", "Tin", "WTI", "Gold", "Silver"]  # chuỗi dùng trong FS01-FS06
TEST_START = {"80/20": "2024-10-07", "90/10": "2025-10-29", "92.5/7.5": "2026-01-30", "95/5": "2026-05-07"}
EDA_END = pd.Timestamp("2023-12-06")  # 1.951 phiên EDA, trước mọi validation/test


def date_gaps() -> pd.DataFrame:
    raw = {}
    for name, f in zip(NAMES, FILES):
        d = pd.read_csv(ROOT / "data/raw" / f"{f}.csv", encoding="utf-8-sig")
        raw[name] = set(pd.to_datetime(d["Date"], format="%m/%d/%Y"))
    df = pd.read_csv(ROOT / "data/processed/dataset_9_commodities_daily.csv", encoding="utf-8-sig", parse_dates=["Date"])
    dates = df["Date"]
    gap = dates.diff().dt.days
    abs_dy = df["Copper"].diff().abs()
    rows = []
    for i in gap[gap >= 6].index:
        a, b = dates[i - 1], dates[i]
        cu = [d for d in raw["Copper"] if a < d < b]
        row = {"row": i, "date_before": a.date(), "date_after": b.date(), "gap_days": int(gap[i]),
               "copper_sessions_missing": len(cu),
               "recoverable_with_fs_series_only": sum(all(d in raw[n] for n in FS_SERIES) for d in cu),
               "abs_dy_after_gap": round(float(abs_dy.loc[i]), 5),
               "before_eda_end": b <= EDA_END}
        row.update({f"missing_{n}": sum(d not in raw[n] for d in cu) for n in NAMES[1:]})
        rows.append(row)
    out = pd.DataFrame(rows)
    assert out["before_eda_end"].all(), "Có khoảng trống lớn nằm sau 06/12/2023 (đoạn validation/test)"
    test_start_idx = int(df.index[dates >= pd.Timestamp(min(TEST_START.values()))][0])
    test_gap = gap[dates >= pd.Timestamp(min(TEST_START.values()))].max()
    print(f"Khoảng cách lớn nhất trong đoạn test dài nhất: {int(test_gap)} ngày")
    norm = abs_dy[gap <= 4].dropna()
    touched_big3 = {
        j for idx in gap[gap >= 19].index for j in range(int(idx), min(int(idx) + 23, len(df)))
    }
    last_big_idx = int(gap[gap >= 6].index.max())
    pd.DataFrame([{
        "normal_n": int(len(norm)),
        "normal_abs_dy_median": round(float(norm.median()), 5),
        "normal_abs_dy_mean": round(float(norm.mean()), 5),
        "normal_abs_dy_p95": round(float(norm.quantile(0.95)), 5),
        "big3_affected_train_targets": len(touched_big3),
        "big3_affected_test_targets": sum(j >= test_start_idx for j in touched_big3),
        "rows_between_last_gap6_and_first_test_window": (test_start_idx - 22) - last_big_idx,
    }]).to_csv(OUT / "date_gaps_impact_summary.csv", index=False)
    kept = set(dates)
    test0 = pd.Timestamp(min(TEST_START.values()))
    segments = {"eda_train (<=06/12/2023)": (dates.min(), EDA_END),
                "truoc_test (07/12/2023-06/10/2024)": (EDA_END + pd.Timedelta(days=1), test0 - pd.Timedelta(days=1)),
                "test_80_20 (>=07/10/2024)": (test0, dates.max())}
    seg = pd.DataFrame([{"segment": k, "copper_sessions_dropped": sum(lo <= d <= hi and d not in kept for d in raw["Copper"])}
                        for k, (lo, hi) in segments.items()])
    seg.to_csv(OUT / "copper_sessions_dropped_by_segment.csv", index=False)
    return out, df


def test_direction(df: pd.DataFrame) -> pd.DataFrame:
    step = df["Copper"].diff()
    rows = []
    for name, start in TEST_START.items():
        m = df["Date"] >= start
        rows.append({"split": name, "n_test": int(m.sum()), "up_pct": (step[m] > 0).mean() * 100,
                     "down_pct": (step[m] < 0).mean() * 100, "flat_sessions": int((step[m] == 0).sum())})
    return pd.DataFrame(rows)


def sa_tpe_paired_median() -> pd.DataFrame:
    m = pd.read_csv(ROOT / "reports/evaluation/grouped_comparison/tables/metrics_by_seed_all_methods.csv")
    keys = ["objective", "fs", "ratio", "scheme", "seed"]
    j = m[m["method"] == "SA-LSTM"].merge(m[m["method"] == "TPE-LSTM"], on=keys, suffixes=("_SA", "_TPE"))
    j["diff"] = j["MAE_TPE"] - j["MAE_SA"]
    # tự kiểm: trung vị theo FS phải khớp bảng nhóm đã dùng trong báo cáo
    ref = pd.read_csv(ROOT / "reports/evaluation/grouped_comparison/tables/g2_sa_vs_tpe_wilcoxon_by_fs.csv")
    mine = j.groupby(["objective", "fs"])["diff"].median().reset_index()
    chk = ref.merge(mine, on=["objective", "fs"])
    assert len(chk) == 12 and (chk["median_diff"] - chk["diff"]).abs().max() < 1e-12
    return (j.groupby("objective")
             .agg(n=("diff", "size"), mean_diff=("diff", "mean"), paired_median_diff=("diff", "median"))
             .reset_index())


if __name__ == "__main__":
    gaps, data = date_gaps()
    gaps.to_csv(OUT / "date_gaps_detail.csv", index=False)
    test_direction(data).to_csv(OUT / "test_window_direction.csv", index=False)
    sa_tpe_paired_median().to_csv(OUT / "sa_tpe_paired_median.csv", index=False)
    for f in ["date_gaps_detail", "date_gaps_impact_summary", "copper_sessions_dropped_by_segment", "test_window_direction", "sa_tpe_paired_median"]:
        print(f"\n== {f}\n", pd.read_csv(OUT / f"{f}.csv").to_string(index=False))
